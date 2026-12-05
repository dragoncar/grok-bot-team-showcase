"""Seeded vote ensemble ("vote7") and hash-chain verification: anonymised excerpt of the experiment code."""
import hashlib, json
from collections import Counter
import numpy as np

SEED = 20261030           # fixed before the first scored draw
METHOD_INDEX = 7          # position of the ensemble ticket in the per-draw ticket list


def pick_top_k(counts, n_numbers, k, rng):
    """Take the k most-voted numbers; break ties among the k-th vote level with the seeded rng."""
    full = {x: counts.get(x, 0) for x in range(1, n_numbers + 1)}
    kth = sorted(full.values(), reverse=True)[k - 1]            # vote level of the k-th number
    sure = sorted(x for x, c in full.items() if c > kth)        # strictly above the cut: always in
    tied = sorted(x for x, c in full.items() if c == kth)       # sorted -> deterministic input order
    need = k - len(sure)
    extra = tied if need == len(tied) else sorted(int(x) for x in rng.choice(tied, size=need, replace=False))
    return sorted(sure + extra)


def vote_ticket(voter_tickets, draw_id, n_front, k_front, n_back, k_back, seed=SEED):
    """voter_tickets: the seven archived tickets of this draw, each {'front': [...], 'back': [...]}."""
    rng = np.random.default_rng([seed, METHOD_INDEX, int(draw_id)])   # one stream per draw
    front = pick_top_k(Counter(x for t in voter_tickets for x in t["front"]), n_front, k_front, rng)
    back = pick_top_k(Counter(x for t in voter_tickets for x in t["back"]), n_back, k_back, rng)  # after front
    return {"front": front, "back": back}


def canonical(obj):      # entries are flat dicts, so sorting the top level is enough
    return json.dumps(dict(sorted(obj.items())), ensure_ascii=False, separators=(",", ":")).encode()


def verify_chain(entries, read_file_sha256):
    """Each entry stores prev_hash, the sha256 of the archived file and its own hash over the other fields."""
    problems, prev = [], "0" * 64
    for i, e in enumerate(entries):
        body = {k: v for k, v in e.items() if k != "entry_hash"}
        if e["prev_hash"] != prev:
            problems.append(f"#{i}: broken link")
        if hashlib.sha256(canonical(body)).hexdigest() != e["entry_hash"]:
            problems.append(f"#{i}: entry hash mismatch")
        if read_file_sha256(e["file"]) != e["file_sha256"]:
            problems.append(f"#{i}: archived file changed")
        prev = e["entry_hash"]
    return problems
