# Derivation and representative code

## 1. Null distribution of matches

A ticket picks $k$ distinct numbers from $\{1,\dots,n\}$; the draw picks $k$ distinct numbers uniformly at random, independently of the ticket (the ticket is archived before the draw). Let $M$ be the number of ticket numbers that appear in the draw.

**Distribution.** All $\binom{n}{k}$ draws are equally likely, and $m$ matches means choosing $m$ of the $k$ ticket numbers and $k-m$ of the $n-k$ others:
$$
P(M=m)=\frac{\binom{k}{m}\binom{n-k}{k-m}}{\binom{n}{k}},\qquad m=0,\dots,k \quad(\text{hypergeometric}).
$$

**Mean.** Write $M=\sum_{i=1}^{k} I_i$ where $I_i=1$ if ticket number $i$ is drawn. A fixed number is in the draw with probability $p=k/n$, so by linearity of expectation (no independence needed)
$$
\mathbb E[M]=k\cdot\frac{k}{n}=\frac{k^2}{n}.
$$

**Variance.** $\operatorname{Var}(I_i)=p(1-p)=\dfrac{k(n-k)}{n^2}$. For $i\neq j$,
$$
P(I_i=I_j=1)=\frac{k(k-1)}{n(n-1)},\qquad
\operatorname{Cov}(I_i,I_j)=\frac{k(k-1)}{n(n-1)}-\frac{k^2}{n^2}=-\frac{k(n-k)}{n^2(n-1)}.
$$
Then
$$
\operatorname{Var}(M)=k\,\frac{k(n-k)}{n^2}-k(k-1)\,\frac{k(n-k)}{n^2(n-1)}
=\frac{k^2(n-k)}{n^2}\Bigl(1-\frac{k-1}{n-1}\Bigr)=\frac{k^2\,(n-k)^2}{n^2\,(n-1)}.
$$

**Numbers used.**

| Pool | $n$ | $k$ | $\mathbb E[M]$ | $\operatorname{Var}(M)$ |
|---|---|---|---|---|
| Game A front | 33 | 6 | $36/33=1.0909$ | $0.7531$ |
| Game A back | 16 | 1 | $1/16=0.0625$ | $0.0586$ |
| Game B front | 35 | 5 | $25/35=0.7143$ | $0.5402$ |
| Game B back | 12 | 2 | $4/12=0.3333$ | $0.2525$ |

Front and back pools are drawn separately, so total matches $T=M_{\text{front}}+M_{\text{back}}$ has mean $\sum\mathbb E$ and variance $\sum\operatorname{Var}$: $\mathbb E[T]=1.153$, $\operatorname{sd}(T)=0.901$ (A); $\mathbb E[T]=1.048$, $\operatorname{sd}(T)=0.890$ (B).

## 2. Test for one method over $N$ draws

Draws are independent, so for method $j$ with per-draw match counts $T_1,\dots,T_N$ the null distribution of $S=\sum_t T_t$ is the $N$-fold convolution of the pmf of $T$. The exact two-sided p-value is
$$
p=\sum_{s:\;P(S=s)\le P(S=s_{\text{obs}})}P(S=s).
$$
No normal approximation is used (counts are small and skewed). For 16 method-by-game tests, Holm's step-down adjustment is applied. To handle "the best of 8 methods", the standardised statistic $z_j=(S_j-N_j\mathbb E[T])/\sqrt{N_j\operatorname{Var}(T)}$ is computed for each method on simulated uniform draw sequences scored against the real archived tickets, and $P(\max_j z_j\ge z_{\max}^{\text{obs}})$ is reported.

## 3. Representative code: seeded ensemble and hash-chain check

The ensemble ticket (`vote7`) takes, for each pool, the numbers with the most votes among the other seven archived tickets of the same draw. Ties at the cut are broken by a generator seeded from a constant, the ensemble's slot and the draw id, so anyone holding the seven tickets can recompute it. All 27 archived ensemble tickets were reproduced this way (`compute_stats.py extract`). The file is `vote_ensemble.py`.

```python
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
```
