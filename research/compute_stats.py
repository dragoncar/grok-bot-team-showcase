#!/usr/bin/env python3
"""Descriptive statistics for the pre-registered randomness study.

Two stages:
  python compute_stats.py extract --repo /path/to/archive_checkout
  python compute_stats.py analyze

`extract` needs the private archive checkout. It writes a redacted
scored_tickets.csv (no raw ticket or draw numbers) plus integrity_checks.json.

`analyze` reads that CSV and prints descriptive means. It does not recompute
exact p-values, Holm adjustments, or chance expectations: official pool sizes
and the official prize table are withheld (parameterized as redacted) so the
games cannot be fingerprinted. Those results are in the shipped results.json,
from a private analysis that used the withheld parameters. The return-vs-cost
figure is also shipped pre-rendered; it cannot be rebuilt without the prize table.
"""
import argparse, csv, datetime as dt, hashlib, json, pathlib, sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
METHODS = ["random", "hot", "cold", "chart", "markov", "bayes", "ml", "vote7"]
VOTERS = METHODS[:7]
PRICE = 2

# Official pool sizes and the official prize table are withheld.
# Game A is a 6-of-N draw plus a bonus number.
# Game B is a 5-of-N draw plus two bonus numbers.
GAMES = {"A": "redacted", "B": "redacted"}
PRIZES = "redacted"


def field(d, prefix):
    """Archive field lookup by name prefix (field names in the archive vary)."""
    return next(v for k, v in d.items() if k.startswith(prefix))


def extract(repo):
    """Score archived tickets. Does not require or write official pool sizes or the prize table."""
    from vote_ensemble import vote_ticket, verify_chain
    root = pathlib.Path(repo) / "archive"
    chain = [json.loads(l) for l in (root / "chain.jsonl").read_text().splitlines() if l.strip()]
    sha = lambda rel: hashlib.sha256((root / rel).read_bytes()).hexdigest() if (root / rel).exists() else None
    problems = verify_chain(chain, sha)
    chain_at = {e["file"]: dt.datetime.fromisoformat(e["appended_at"]) for e in chain}
    chain_sha = {e["file"]: e["file_sha256"] for e in chain}

    rows, vote_ok, vote_n, lead_min = [], 0, 0, None
    mismatches = []
    game_dirs = sorted(p for p in root.iterdir() if p.is_dir())
    for gd in game_dirs:
        issues = sorted(p for p in gd.iterdir() if p.is_dir() and (p / "result.json").exists())
        if not issues:
            continue
        first = json.loads((issues[0] / "prediction.json").read_text())["tickets"][0]
        # k is already stated in the public write-up (6-of-N vs 5-of-N); n is not inferred or written.
        g = "A" if len(first["front"]) == 6 else "B"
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
                leads.append((cutoff - chain_at[rel]).total_seconds() / 3600)
                for t in p["tickets"]:
                    if t["method"] in METHODS:
                        tickets[t["method"]] = t
            lead = min(leads)
            lead_min = lead if lead_min is None else min(lead_min, lead)
            stored = {s["method"]: s for s in res["scores"]}
            if "vote7" in tickets:
                # Infer the front/back ranges from this draw's archived tickets only; do not record them.
                fronts = [x for m in VOTERS if m in tickets for x in tickets[m]["front"]] + list(tickets["vote7"]["front"]) + list(af)
                backs = [x for m in VOTERS if m in tickets for x in tickets[m]["back"]] + list(tickets["vote7"]["back"]) + list(ab)
                n_front, k_front = max(fronts), len(tickets["vote7"]["front"])
                n_back, k_back = max(backs), len(tickets["vote7"]["back"])
                again = vote_ticket([tickets[m] for m in VOTERS], d.name, n_front, k_front, n_back, k_back)
                vote_n += 1
                vote_ok += (again["front"], again["back"]) == (tickets["vote7"]["front"], tickets["vote7"]["back"])
            for m in METHODS:
                if m not in tickets:
                    continue
                t = tickets[m]
                mf, mb = len(set(t["front"]) & set(af)), len(set(t["back"]) & set(ab))
                s = stored[m]
                if (s["m_front"], s["m_back"]) != (mf, mb):
                    mismatches.append(f"{g}{idx}:{m}: stored match counts differ")
                rows.append(dict(game=g, draw=idx, method=m, lead_hours=round(lead, 2),
                                 m_front=mf, m_back=mb))
    ots = json.loads((root / "ots_status.json").read_text())["items"]
    out = dict(chain_entries=len(chain), chain_problems=problems,
               files_with_ots_proof=len(ots),
               ots_status_counts={s: sum(i["status"] == s for i in ots) for s in {i["status"] for i in ots}},
               ots_note="Status produced by the project's own verification script; not independently verified by a third party.",
               min_hours_between_chain_entry_and_cutoff=round(lead_min, 2),
               vote_ensemble_recomputed=f"{vote_ok}/{vote_n} archived ensemble tickets reproduced from the seven voter tickets and the seeded tie-break",
               score_recomputation_mismatches=mismatches,
               redaction_note="Official pool sizes and the official prize table are withheld. The public CSV has match counts only.")
    with open(HERE / "scored_tickets.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["game", "draw", "method", "lead_hours", "m_front", "m_back"])
        w.writeheader(); w.writerows(rows)
    (HERE / "integrity_checks.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def read_rows():
    with open(HERE / "scored_tickets.csv") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        r["draw"] = int(r["draw"])
        r["m_front"] = int(r["m_front"])
        r["m_back"] = int(r["m_back"])
        r["lead_hours"] = float(r["lead_hours"])
    return rows


def analyze():
    """Print descriptive means from the redacted CSV. Does not recompute p-values or overwrite results.json."""
    rows = read_rows()
    print(f"{len(rows)} tickets in scored_tickets.csv")
    print("Official pool sizes and prize table: redacted")
    print("Exact p-values are in results.json (private analysis); they cannot be recomputed from this package.")
    print()
    print(f"{'game':<6} {'method':<10} {'n':>4} {'mean_front':>12} {'mean_back':>12} {'mean_total':>12}")
    for g in ("A", "B"):
        for m in METHODS:
            rr = [r for r in rows if r["game"] == g and r["method"] == m]
            if not rr:
                continue
            n = len(rr)
            sf = sum(r["m_front"] for r in rr)
            sb = sum(r["m_back"] for r in rr)
            print(f"{g:<6} {m:<10} {n:>4} {sf/n:12.3f} {sb/n:12.3f} {(sf+sb)/n:12.3f}")
    shipped = HERE / "results.json"
    if shipped.exists():
        res = json.loads(shipped.read_text())
        print("\nShipped overall (from private analysis):")
        print(json.dumps(res.get("overall"), indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extract"); e.add_argument("--repo", required=True)
    sub.add_parser("analyze")
    a = ap.parse_args()
    sys.path.insert(0, str(HERE))
    extract(a.repo) if a.cmd == "extract" else analyze()
