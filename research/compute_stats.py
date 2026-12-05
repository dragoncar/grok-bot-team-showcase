#!/usr/bin/env python3
"""Reproducible statistics for the anti-prediction experiment.

Two stages:
  python compute_stats.py extract --repo /path/to/archive_checkout   # read-only; writes scored_tickets.csv + integrity_checks.json
  python compute_stats.py analyze                                    # reads scored_tickets.csv; writes results.json + fig*.png

`extract` needs the private archive checkout; `analyze` needs only the anonymised CSV shipped here.
Game A = pick 6 of 33 + 1 of 16.  Game B = pick 5 of 35 + 2 of 12.  Cost: 2 currency units per ticket.
"""
import argparse, csv, datetime as dt, hashlib, json, pathlib, sys
from math import comb
import numpy as np

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
METHODS = ["random", "hot", "cold", "chart", "markov", "bayes", "ml", "vote7"]
VOTERS = METHODS[:7]
GAMES = {"A": dict(nf=33, kf=6, nb=16, kb=1), "B": dict(nf=35, kf=5, nb=12, kb=2)}
PRICE = 2
# fixed-prize table: (front_matches, back_matches) -> (tier, prize_low, prize_high); None = floating tier (not counted)
PRIZES = {
    "A": {(6, 1): (1, None, None), (6, 0): (2, None, None), (5, 1): (3, 3000, 3000), (5, 0): (4, 200, 200),
          (4, 1): (4, 200, 200), (4, 0): (5, 10, 10), (3, 1): (5, 10, 10), (2, 1): (6, 5, 5), (1, 1): (6, 5, 5),
          (0, 1): (6, 5, 5)},
    "B": {(5, 2): (1, None, None), (5, 1): (2, None, None), (5, 0): (3, 5000, 6666), (4, 2): (3, 5000, 6666),
          (4, 1): (4, 300, 380), (4, 0): (5, 150, 200), (3, 2): (5, 150, 200), (3, 1): (6, 15, 18),
          (2, 2): (6, 15, 18), (3, 0): (7, 5, 7), (2, 1): (7, 5, 7), (1, 2): (7, 5, 7), (0, 2): (7, 5, 7)},
}


# ---------------------------------------------------------------- hypergeometric helpers
def hyp_pmf(n, k_marked, k_drawn):
    """P(M=m): m of the k_marked numbers on a ticket appear among the k_drawn drawn from n."""
    return np.array([comb(k_marked, m) * comb(n - k_marked, k_drawn - m) / comb(n, k_drawn)
                     for m in range(k_drawn + 1)])


def hyp_mean_var(n, k):
    mu = k * k / n
    var = k * (k / n) * (1 - k / n) * (n - k) / (n - 1)
    return mu, var


def sum_pmf(pmf, N):
    out = np.array([1.0])
    for _ in range(N):
        out = np.convolve(out, pmf)
    return out


def exact_two_sided(pmf_sum, s_obs):
    """Two-sided exact p: total probability of outcomes no more likely than the observed sum."""
    return float(min(1.0, pmf_sum[pmf_sum <= pmf_sum[s_obs] * (1 + 1e-9)].sum()))


def pmf_total(g, which):
    G = GAMES[g]
    pf, pb = hyp_pmf(G["nf"], G["kf"], G["kf"]), hyp_pmf(G["nb"], G["kb"], G["kb"])
    return {"front": pf, "back": pb, "total": np.convolve(pf, pb)}[which]


def field(d, prefix):
    """Archive field lookup by name prefix (the archive's own field names carry location/currency suffixes)."""
    return next(v for k, v in d.items() if k.startswith(prefix))


# ---------------------------------------------------------------- extract (needs the private archive checkout)
def tier_of(g, mf, mb):
    return PRIZES[g].get((mf, mb), (0, 0, 0))


def extract(repo):
    from vote_ensemble import vote_ticket, verify_chain
    root = pathlib.Path(repo) / "archive"
    chain = [json.loads(l) for l in (root / "chain.jsonl").read_text().splitlines() if l.strip()]
    sha = lambda rel: hashlib.sha256((root / rel).read_bytes()).hexdigest() if (root / rel).exists() else None
    problems = verify_chain(chain, sha)
    chain_at = {e["file"]: dt.datetime.fromisoformat(e["appended_at"]) for e in chain}
    chain_sha = {e["file"]: e["file_sha256"] for e in chain}

    rows, checks, vote_ok, vote_n, lead_min = [], [], 0, 0, None
    mismatches = []
    game_dirs = sorted(p for p in root.iterdir() if p.is_dir())
    for gd in game_dirs:
        issues = sorted(p for p in gd.iterdir() if p.is_dir() and (p / "result.json").exists())
        if not issues:
            continue
        first = json.loads((issues[0] / "prediction.json").read_text())["tickets"][0]
        g = "A" if len(first["front"]) == 6 else "B"
        G = GAMES[g]
        for idx, d in enumerate(issues, start=1):
            res = json.loads((d / "result.json").read_text())
            af, ab = res["actual"]["front"], res["actual"]["back"]
            tickets, files = {}, [d / "prediction.json"] + [d / "prediction_vote7.json"] * (d / "prediction_vote7.json").exists()
            leads = []
            for f in files:
                rel = str(f.relative_to(root))
                assert chain_sha.get(rel) == sha(rel), "file not in chain or modified"
                p = json.loads(f.read_text())
                cutoff = dt.datetime.fromisoformat(field(p, "archive_cutoff"))
                leads.append((cutoff - chain_at[rel]).total_seconds() / 3600)   # hours between chain entry and cutoff
                for t in p["tickets"]:
                    if t["method"] in METHODS:
                        tickets[t["method"]] = t
            lead = min(leads)
            lead_min = lead if lead_min is None else min(lead_min, lead)
            stored = {s["method"]: s for s in res["scores"]}
            if "vote7" in tickets:        # recompute the ensemble ticket from the seven voters' archived tickets
                again = vote_ticket([tickets[m] for m in VOTERS], d.name, G["nf"], G["kf"], G["nb"], G["kb"])
                vote_n += 1
                vote_ok += (again["front"], again["back"]) == (tickets["vote7"]["front"], tickets["vote7"]["back"])
            for m in METHODS:
                if m not in tickets:
                    continue
                t = tickets[m]
                mf, mb = len(set(t["front"]) & set(af)), len(set(t["back"]) & set(ab))
                tier, lo, hi = tier_of(g, mf, mb)
                s = stored[m]
                if (s["m_front"], s["m_back"]) != (mf, mb):
                    mismatches.append(f"{g}{idx}:{m}: stored match counts differ")
                if tier and lo is not None:
                    if field(s, "prize") not in (lo, hi):
                        mismatches.append(f"{g}{idx}:{m}: stored prize not in table")
                elif field(s, "prize") != 0:
                    mismatches.append(f"{g}{idx}:{m}: prize on non-prize ticket")
                prize = field(s, "prize")
                rows.append(dict(game=g, draw=idx, method=m, ticket_front=" ".join(map(str, t["front"])),
                                 ticket_back=" ".join(map(str, t["back"])), actual_front=" ".join(map(str, af)),
                                 actual_back=" ".join(map(str, ab)), lead_hours=round(lead, 2), m_front=mf,
                                 m_back=mb, prize_tier=tier if prize else 0, prize_units=prize))
    ots = json.loads((root / "ots_status.json").read_text())["items"]
    out = dict(chain_entries=len(chain), chain_problems=problems,
               files_with_ots_proof=len(ots), ots_status_counts={s: sum(i["status"] == s for i in ots) for s in {i["status"] for i in ots}},
               ots_note="Status produced by the project's own verification script; not independently verified by a third party.",
               min_hours_between_chain_entry_and_cutoff=round(lead_min, 2),
               vote_ensemble_recomputed=f"{vote_ok}/{vote_n} archived ensemble tickets reproduced from the seven voter tickets and the seeded tie-break",
               score_recomputation_mismatches=mismatches)
    with open(HERE / "scored_tickets.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (HERE / "integrity_checks.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


# ---------------------------------------------------------------- analyze (needs only the CSV)
def read_rows():
    with open(HERE / "scored_tickets.csv") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in ("draw", "m_front", "m_back", "prize_tier", "prize_units"):
            r[k] = int(r[k])
        for k in ("ticket_front", "ticket_back", "actual_front", "actual_back"):
            r[k] = [int(x) for x in r[k].split()]
    return rows


def holm(ps):
    order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * ps[i]); adj[i] = min(1.0, run)
    return adj


def monte_carlo_max(rows, g, K=200_000, seed=2026, chunk=50_000):
    """Joint null test with the real tickets: simulate K uniform random draw sequences, score the archived tickets,
    record the largest standardised total-match statistic over the methods (multiplicity-aware)."""
    G = GAMES[g]; rng = np.random.default_rng(seed)
    draws = sorted({r["draw"] for r in rows if r["game"] == g})
    methods = [m for m in METHODS if any(r["method"] == m and r["game"] == g for r in rows)]
    mu = sum(hyp_mean_var(G[a], G[b])[0] for a, b in (("nf", "kf"), ("nb", "kb")))
    var = sum(hyp_mean_var(G[a], G[b])[1] for a, b in (("nf", "kf"), ("nb", "kb")))
    n_m = {m: sum(1 for r in rows if r["game"] == g and r["method"] == m) for m in methods}
    obs = {m: sum(r["m_front"] + r["m_back"] for r in rows if r["game"] == g and r["method"] == m) for m in methods}
    z_obs = {m: (obs[m] - n_m[m] * mu) / np.sqrt(n_m[m] * var) for m in methods}
    max_sim = np.empty(K); min_sim = np.empty(K)
    for s in range(0, K, chunk):
        k = min(chunk, K - s); S = {m: np.zeros(k) for m in methods}
        for dr in draws:
            fm = np.zeros((k, G["nf"]), bool); bm = np.zeros((k, G["nb"]), bool)
            fm[np.arange(k)[:, None], np.argsort(rng.random((k, G["nf"])), 1)[:, :G["kf"]]] = True
            bm[np.arange(k)[:, None], np.argsort(rng.random((k, G["nb"])), 1)[:, :G["kb"]]] = True
            for r in rows:
                if r["game"] == g and r["draw"] == dr:
                    S[r["method"]] += fm[:, np.array(r["ticket_front"]) - 1].sum(1) + bm[:, np.array(r["ticket_back"]) - 1].sum(1)
        Z = np.stack([(S[m] - n_m[m] * mu) / np.sqrt(n_m[m] * var) for m in methods], 1)
        max_sim[s:s + k] = Z.max(1); min_sim[s:s + k] = Z.min(1)
    zmax, zmin = max(z_obs.values()), min(z_obs.values())
    return dict(K=K, z_obs={m: round(float(v), 3) for m, v in z_obs.items()}, best_method=[m for m in z_obs if z_obs[m] == max(z_obs.values())][0],
                p_best_method_beats_chance=float((max_sim >= zmax - 1e-12).mean()),
                p_worst_method_below_chance=float((min_sim <= zmin + 1e-12).mean()))


def analyze():
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rows = read_rows(); res = {"games": {}}
    ntickets = len(rows)
    res["scored_draws"] = {g: len({r["draw"] for r in rows if r["game"] == g}) for g in GAMES}
    res["total_tickets"] = ntickets
    res["tickets_per_game"] = {g: sum(r["game"] == g for r in rows) for g in GAMES}
    res["min_lead_hours_before_cutoff"] = min(r["lead_hours"] for r in rows)
    allp = []
    for g, G in GAMES.items():
        mu_f, var_f = hyp_mean_var(G["nf"], G["kf"]); mu_b, var_b = hyp_mean_var(G["nb"], G["kb"])
        gres = dict(expected_front=mu_f, expected_back=mu_b, expected_total=mu_f + mu_b,
                    sd_front=var_f ** .5, sd_back=var_b ** .5, sd_total=(var_f + var_b) ** .5, methods={})
        for m in METHODS:
            rr = [r for r in rows if r["game"] == g and r["method"] == m]
            if not rr:
                continue
            N = len(rr); sf = sum(r["m_front"] for r in rr); sb = sum(r["m_back"] for r in rr)
            e = dict(N=N, sum_front=sf, sum_back=sb, mean_front=sf / N, mean_back=sb / N, mean_total=(sf + sb) / N,
                     p_front=exact_two_sided(sum_pmf(pmf_total(g, "front"), N), sf),
                     p_back=exact_two_sided(sum_pmf(pmf_total(g, "back"), N), sb),
                     p_total=exact_two_sided(sum_pmf(pmf_total(g, "total"), N), sf + sb),
                     cost=PRICE * N, prize_won=sum(r["prize_units"] for r in rr),
                     tickets_with_prize=sum(r["prize_units"] > 0 for r in rr),
                     prize_by_tier={str(t): sum(r["prize_tier"] == t for r in rr) for t in sorted({r["prize_tier"] for r in rr if r["prize_tier"]})},
                     ci95_halfwidth_null=1.96 * (var_f + var_b) ** .5 / N ** .5)
            gres["methods"][m] = e; allp.append((g, m, e["p_total"]))
        # expected fixed-prize return per ticket under the null (floating top tiers excluded)
        pf, pb = pmf_total(g, "front"), pmf_total(g, "back")
        lo = sum(pf[mf] * pb[mb] * (v[1] or 0) for (mf, mb), v in PRIZES[g].items())
        hi = sum(pf[mf] * pb[mb] * (v[2] or 0) for (mf, mb), v in PRIZES[g].items())
        gres["expected_fixed_prize_per_ticket"] = dict(low_table=lo, high_table=hi, cost=PRICE)
        gres["monte_carlo_max_statistic"] = monte_carlo_max(rows, g)
        res["games"][g] = gres
    adj = holm(np.array([p for _, _, p in allp]))
    for (g, m, _), a in zip(allp, adj):
        res["games"][g]["methods"][m]["p_total_holm_16_tests"] = float(a)
    tot_cost = sum(e["cost"] for g in res["games"].values() for e in g["methods"].values())
    tot_won = sum(e["prize_won"] for g in res["games"].values() for e in g["methods"].values())
    res["overall"] = dict(cost=tot_cost, prize_won=tot_won, net=tot_won - tot_cost,
                          return_ratio=tot_won / tot_cost, tickets_with_prize=sum(e["tickets_with_prize"] for g in res["games"].values() for e in g["methods"].values()))
    (HERE / "results.json").write_text(json.dumps(res, indent=1))
    make_figures(rows, res, plt)
    print(json.dumps(res["overall"], indent=1), res["scored_draws"], ntickets)


def make_figures(rows, res, plt):
    cols = dict(zip(METHODS, ["#7f7f7f", "#d62728", "#1f77b4", "#ff7f0e", "#2ca02c", "#9467bd", "#8c564b", "#e377c2"]))
    names = dict(random="random\n(control)", hot="hot", cold="cold", chart="chart", markov="markov", bayes="bayes", ml="ml", vote7="vote7\n(ensemble)")
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), facecolor="white")
    for ax, (g, label) in zip(axes, [("A", "Game A (6 of 33 + 1 of 16)"), ("B", "Game B (5 of 35 + 2 of 12)")]):
        gr = res["games"][g]; ms = list(gr["methods"]); x = np.arange(len(ms)); mu = gr["expected_total"]
        hw = [gr["methods"][m]["ci95_halfwidth_null"] for m in ms]
        ax.axhline(mu, color="black", ls="--", lw=1.2, label=f"expected under chance = {mu:.3f}")
        for i, m in enumerate(ms):
            e = gr["methods"][m]
            ax.errorbar(i, e["mean_total"], yerr=hw[i], fmt="o", color=cols[m], capsize=5, ms=8, lw=1.8)
            ax.text(i, e["mean_total"] + hw[i] + .03, f"n={e['N']}", ha="center", fontsize=8, color="#444444")
        ax.set_xticks(x); ax.set_xticklabels([names[m] for m in ms], fontsize=9)
        ax.set_ylabel("mean matched numbers per ticket (front + back)"); ax.set_title(label)
        ax.set_ylim(0, 2.6); ax.grid(axis="y", alpha=.3); ax.legend(loc="upper left", fontsize=9, frameon=False)
    fig.suptitle("Observed mean matches per method vs. chance expectation\n(error bars: observed mean +/- 1.96 standard errors under the chance model; a bar that crosses the dashed line is consistent with chance)", fontsize=10)
    fig.tight_layout(); fig.savefig(HERE / "fig1_mean_matches.png", dpi=200, facecolor="white"); plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), facecolor="white")
    for ax, (g, label) in zip(axes, [("A", "Game A"), ("B", "Game B")]):
        draws = sorted({r["draw"] for r in rows if r["game"] == g})
        ax.plot([0] + draws, [0] + [PRICE * d for d in draws], color="black", ls="--", lw=2, label=f"cumulative cost per method ({PRICE} units/draw)")
        for m in METHODS:
            rr = {r["draw"]: r["prize_units"] for r in rows if r["game"] == g and r["method"] == m}
            if not rr:
                continue
            ds = sorted(rr); cum = np.cumsum([rr[d] for d in ds])
            ax.step([0] + ds, [0] + list(cum), where="post", color=cols[m], lw=1.8, label=m)
        ax.set_xlabel("scored draw #"); ax.set_ylabel("cumulative simulated prize (currency units)")
        ax.set_title(f"{label}: simulated fixed-prize return vs cost"); ax.grid(alpha=.3)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=5, fontsize=9, frameon=False)
    fig.tight_layout(rect=(0, 0.1, 1, 1)); fig.savefig(HERE / "fig2_return_vs_cost.png", dpi=200, facecolor="white"); plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extract"); e.add_argument("--repo", required=True)
    sub.add_parser("analyze")
    a = ap.parse_args()
    sys.path.insert(0, str(HERE))
    extract(a.repo) if a.cmd == "extract" else analyze()
