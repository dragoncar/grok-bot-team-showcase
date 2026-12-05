# 9. Contribution evidence

All numbers come from `git log` of every repository under the `dragoncar` account (25 repos), computed on 2026-12-05 UTC. Method and script: [scripts/contribution_stats.py](../scripts/contribution_stats.py). Raw tables: [data/](../data/).

## Summary

| Metric | Value |
|---|---|
| Repositories | 25 (24 private, 1 public) |
| Non-merge commits, all branches | 3,617 |
| First / last commit (UTC) | 2026-08-24 / 2026-12-05 |
| Distinct UTC days with a commit | 59 |
| Busiest week | week of 2026-10-19: 1,164 commits |
| Repos with commits since 2026-11-22 (last two weeks) | 10 |

![Commits per week](../images/commits-per-week.png)

![Cumulative commits and active repos](../images/cumulative-and-active-repos.png)

![All repositories](../images/repo-overview.png)

## Top repositories by commits

| Repo (role) | Commits | Active days (UTC) | Period (UTC) |
|---|---:|---:|---|
| cat2 (desktop writing app) | 2,221 | 26 | 2026-10-21 to 2026-11-21 |
| cat-platform (earlier writing platform) | 342 | 5 | 2026-10-18 to 2026-11-03 |
| bots-memory (team memory repo) | 246 | 27 | 2026-10-22 to 2026-12-04 |
| tanjibuding-zhuanzheng (video column workspace) | 149 | 6 | 2026-11-28 to 2026-12-04 |
| cat2-Next (next-gen prototypes) | 144 | 2 | 2026-11-23 to 2026-11-24 |
| AbuKit (video review tooling) | 109 | 4 | 2026-11-26 to 2026-12-02 |
| lottery-anti-prediction (research experiment, daily runs) | 95 | 36 | 2026-10-31 to 2026-12-05 |

Full per-repo table: [data/per-repo-stats.csv](../data/per-repo-stats.csv).

## How to read these numbers

- **Counts are non-merge commits across all branches** (`git log --all --no-merges`). Rewritten or deleted branches are not counted.
- **Authorship is mixed.** Most commits are authored by AI coding agents (Grok Bot agents and external coding agents running in "lanes"), some by the owner's own account. The owner directs the work; gates and tests decide what merges. Some commits are automatic hourly task-list updates.
- **Line counts are gross churn, not product size.** In source-type files (ts, tsx, js, jsx, mjs, py, html, css, sh, sql; excluding lockfiles, vendored or build directories, and data formats like JSON/CSV/SVG): about **2.46 million lines added and 0.11 million deleted** over the whole history across 24 repos (one repo's commits were counted without line stats because its history is mostly media). These include generated and prototype HTML, so treat them as an upper bound.
- Dates are UTC. Repositories are private; only counts and names are shown.
