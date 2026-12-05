# 12. Pre-registered randomness study

This is a **research project**: a pre-registered social-science experiment. It asks whether popular number-picking heuristics, and claims that an AI can “predict” the next draw, beat ordinary random choice on a public lottery. Commitments are logged in a tamper-evident archive before each draw, then scored against the real result.

**It is not a gambling tool and not a prediction tool.** Nothing is purchased. Simulated prizes exist only to compare methods on a common payoff table; that money figure is an experimental cost, not a performance pitch.

## Research question

If draws are independent and uniform, every fixed ticket has the same match distribution, and no selection method should beat a random control. Advice of the usual kinds — hot numbers, cold numbers, trend charts, Markov chains, Bayesian updating, machine-learning scores, and a majority-vote ensemble — is rarely tested out of sample. This experiment tests them prospectively.

Two anonymized games from the same public lottery are used: **Game A** (a 6-of-N draw plus a bonus number) and **Game B** (a 5-of-N draw plus two bonus numbers). Official pool sizes are withheld so the games cannot be fingerprinted. Cost in the simulation is 2 currency units per ticket.

## Method

- **Eight tickets per draw:** `random` (control), `hot`, `cold`, `chart`, `markov`, `bayes`, `ml`, and `vote7` (a majority ensemble of the other seven, with ties broken by a seeded generator).
- **Archive before cutoff.** Each prediction records data hash, code hash, seed rule and package versions, and is appended to a SHA-256 hash chain (70 entries). Every prediction used here was chained at least 2.78 hours before its cutoff.
- **Timestamps.** Archived files also carry OpenTimestamps proofs anchored in Bitcoin blocks. The project’s own scripts report 40 of 40 verified. **Those checks were run with the project’s own scripts; no third party has independently verified them.**
- **Scoring.** Match counts are recomputed from archived tickets and results (0 mismatches). All 27 archived ensemble tickets were reproduced from the seven voter tickets and the seeded tie-break. Exploratory tuned variants from development are excluded.
- **Statistics.** Under the null, matches follow a hypergeometric law (derivation in [research/derivation_and_code.md](../research/derivation_and_code.md)). Exact two-sided p-values use an N-fold convolution of that pmf. Multiplicity is handled by Holm adjustment over 16 method-by-game tests, and by a Monte Carlo max-statistic test (200,000 simulated draw sequences) for “the best of eight methods in a game.”

Code and data for this write-up live in [research/](../research/): `vote_ensemble.py`, `compute_stats.py`, a redacted `scored_tickets.csv` (match counts only; no raw ticket or draw numbers), and the integrity and results JSON files. Official pool sizes and the official prize table are parameterized as redacted in the published `compute_stats.py`, so exact p-values, chance expectations, and the return-vs-cost figure cannot be recomputed from the public package. `python research/compute_stats.py analyze` reprints descriptive means from the CSV. The p-values and overall prize totals in `results.json`, and the two figures below, come from a private analysis that used the withheld parameters. The private archive checkout is not included.

## Results so far (30 scored draws: 15 per game; 237 tickets)

This is an early read: the planned sample is about 100 draws per game, so the current file is roughly 15% of the plan. With N = 15, only large effects are detectable.

| Method | A mean (n) | A p | B mean (n) | B p |
|---|---|---|---|---|
| random | 1.200 (15) | 0.89 | 1.133 (15) | 0.67 |
| hot | 1.133 (15) | 1.00 | 0.933 (15) | 0.77 |
| cold | 1.600 (15) | 0.062 | **1.867 (15)** | **0.0008** |
| chart | 1.267 (15) | 0.67 | 1.200 (15) | 0.47 |
| markov | 1.067 (15) | 0.78 | 0.800 (15) | 0.31 |
| bayes | 1.200 (15) | 0.89 | 0.933 (15) | 0.77 |
| ml | 1.067 (15) | 0.78 | 1.133 (15) | 0.67 |
| vote7 | 1.143 (14) | 1.00 | 1.077 (13) | 0.88 |

(`vote7` was added after the first draw of each game.) Seven of eight methods per game are indistinguishable from chance. The random control sits close to chance. Official expected match counts are withheld with the pool sizes.

**Game B, `cold` method: an anomaly pending retest, not evidence that the method works.** It has 28 matches over 15 tickets, well above chance (exact p = 0.0008; Holm-adjusted over 16 tests p = 0.0125; max-statistic p = 0.0048 within Game B). That figure survives correction nominally, but it is one of 16 tests, unreplicated, small-sample, and the `cold` ticket barely changes between draws, so a few repeated numbers drive it. It is a hypothesis to retest on new draws. Game A’s `cold` leans the same way but is not significant (p = 0.062).

![Mean matches vs chance](../images/research-mean-matches.png)

Experimental cost in the simulation: 474 currency units “spent,” 112 returned in fixed prizes (23.6%; 18 winning tickets). Floating top-tier prizes are excluded (none were hit). Official expected returns under the prize table are withheld with that table. `cold` in B returned 40 on 30 spent, the only method above cost in this early sample — the same unreplicated anomaly, not a reason to treat the method as validated.

![Simulated return vs cost](../images/research-return-vs-cost.png)

## Limitations

- Small sample (15 scored draws per game) against a plan of about 100.
- OpenTimestamps verification is by the project’s own scripts only.
- Prize table covers fixed prizes only.
- Game pool sizes are those of a real public lottery, described here only as Game A (a 6-of-N draw plus a bonus number) and Game B (a 5-of-N draw plus two bonus numbers). Official pool sizes and the prize table are withheld.
