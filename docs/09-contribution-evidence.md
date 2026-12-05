# 9. Contribution evidence

**One method, used for every headline total on this page and in the README.** A full-account pass over every repository under the owner account, compiled 2026-12-04 (source worksheet in Pacific Time; the calendar span below is 2026-08-24 to 2026-12-04).

- Count every commit reachable from any ref (branches and pull-request heads), de-duplicated by hash.
- Drop merge commits and GitHub squash duplicates (the squash commit would otherwise double-count the same work).
- Line counts skip lockfiles, minified/generated/vendored/build output, fixtures, archives, snapshots, SVG, and binaries. Code = ts/js/py/css/html/sql/sh and similar; docs = md/txt. Totals are **upper bounds** (rebased or cherry-picked copies can have different hashes; some repos include generated assets).
- “Active days” are distinct calendar days with a commit in that worksheet (Pacific Time). They can differ by one day from a UTC calendar count.
- Authorship is read from the commit author, then `Co-authored-by` trailers. When the only identity is the **owner account**, the commit is called **unattributed**: most of those are still AI-generated, but git cannot say which tool wrote them.

This replaces an earlier pass that counted 25 repos and 3,617 non-merge commits without dropping squash duplicates and without this showcase repo. That older total is retired. Do not add the two together.

## Summary

| Metric | Value |
|---|---|
| Repositories | **26** (25 private, 1 public), including this showcase |
| Commits on any ref | **5,143** |
| Work commits (merges and squash duplicates removed) | **3,797** |
| Merged pull requests | **1,068** |
| Filtered code lines | **+2,465,175 / −109,216** (upper bound) |
| Filtered doc lines | +216,545 / −8,075 |
| Span | **2026-08-24 to 2026-12-04** (57 distinct active days) |
| Agent-team repo work starts | 2026-10-17 (earlier dates are pre-team utilities and prototypes) |

![Commits per week](../images/commits-per-week.png)

![Cumulative commits and active repos](../images/cumulative-and-active-repos.png)

![All repositories](../images/repo-overview.png)

The two weekly charts are trend pictures from an earlier all-branch pass. Use them to see *when* work happened, not as a second grand total. The repository-overview image and [data/per-repo-stats.csv](../data/per-repo-stats.csv) use the same work-commit method as the headline totals, with English project names (internal repository identifiers are omitted).

## The writing platform, in two counts

The main writing-app repo should not be quoted as a single commit number:

| Scope | Commits |
|---|---:|
| All refs (branches and pull-request heads) | 3,449 |
| Work commits (merges and squash duplicates removed) | 2,405 |
| Development branch (`dev`) only | **1,769** |

## All AI work — who produced the 3,797 work commits

Specialist agents and coding tools did almost all of this. The **owner account** is a machine identity many tools commit through; it is not a claim that a person typed the lines.

| Source group | Work commits | What it means |
|---|---:|---|
| Senior-engineer agent, typed under its own name | 96 | Named identity, not a lane and not an archive save |
| Senior-engineer agent, lane output under its name | 16 | Lane work committed under that agent's name |
| Senior-engineer agent, archive / WIP snapshots | 35 | Snapshots of other lanes' unsaved work — not authorship |
| Senior-engineer agent, its own pull-request branches | 129 | Under its control; git cannot split its typing from lanes it launched |
| Senior-engineer agent, orchestrated lanes | 937 | DeepSeek, Z.ai, and Claude lanes it dispatched, reviewed, and merged (line counts here are an upper bound) |
| **Senior-engineer agent, subtotal** | **1,213** | |
| Other named specialist agents | 423 | Commits that carry another team agent's configured name |
| Other identifiable AI tools | 1,216 | Claude, Cursor, Codex, Z.ai tooling, and other lanes outside that tenure window |
| Unattributed (owner account) | 945 | Source not identifiable from git; mostly AI-generated |
| **All work commits** | **3,797** | |

Of the 1,068 merged pull requests, 841 are in the writing-app repo. Git cannot prove who clicked merge (all merges go through the owner account).

**Non-git work** on the shared machine (about 125 folders, roughly 59,000 files, including tens of thousands of images and hundreds of videos) is an inventory only: no reliable authorship or dates, and third-party files cannot be separated. It is **not** added to the 3,797.

## How to read the rest

- The owner directs the work; gates and tests decide what merges.
- Dates in [data/per-repo-stats.csv](../data/per-repo-stats.csv) are Pacific Time, matching the 2026-12-04 work-commit pass. [data/commits-per-week.csv](../data/commits-per-week.csv) supports the weekly charts only and is not a second total.
