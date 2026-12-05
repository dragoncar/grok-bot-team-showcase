> **Time-limited public showcase. Available for 3 days only.**
> **Available until: 2026-12-08 04:00 (UTC)**

# Grok Bot team showcase

A personal team of **11 specialized Grok Bot agents**, run by one person (GitHub: [`dragoncar`](https://github.com/dragoncar)), that plans, builds, and ships real work: a desktop writing app, interactive science pages, video production, small web tools, and a shared skills library. This repo is a curated, sanitized look at how that team is organized and what it has produced. It contains no private repository contents.

![Team architecture](images/team-architecture.png)

## What to look at in 2 minutes

| If you want to see... | Open |
|---|---|
| How the agents split work and coordinate | [docs/01-team-and-coordination.md](docs/01-team-and-coordination.md) |
| The shared-memory design and sample rules | [docs/02-memory-repo-design.md](docs/02-memory-repo-design.md), [examples/memory-repo/](examples/memory-repo/) |
| **Engineering**: a real desktop app built by agents (Electron + React + Python), tests, gates | [docs/03-engineering.md](docs/03-engineering.md) |
| Interactive 3D science pages | [docs/04-interactive-science-pages.md](docs/04-interactive-science-pages.md) |
| Reusable skills the team wrote (with a runnable check) | [docs/05-skills.md](docs/05-skills.md), [skills/](skills/) |
| Small web tools | [docs/06-mini-tools.md](docs/06-mini-tools.md) |
| Video production pipeline (one 60 s finished excerpt) | [docs/08-video-production.md](docs/08-video-production.md) |
| Character animation: pipeline and a 6 s pilot sample (no finished episodes yet) | [docs/07-animation.md](docs/07-animation.md) |
| **Proof of sustained work** (commits, repos, charts) | [docs/09-contribution-evidence.md](docs/09-contribution-evidence.md) |
| Open-source roadmap (MIT, timing TBD) | [docs/10-roadmap.md](docs/10-roadmap.md), [LICENSE](LICENSE) |
| How the team plans, builds, accepts, and reviews | [docs/11-how-we-build.md](docs/11-how-we-build.md) |
| Pre-registered randomness study (a social-science experiment) | [docs/12-research.md](docs/12-research.md) |
| Scheduler: routines and run counts | [docs/13-automation.md](docs/13-automation.md) |

## Numbers (one method; see [docs/09](docs/09-contribution-evidence.md))

Work commits = every commit reachable from any ref, minus merge commits and GitHub squash duplicates, de-duplicated by hash. Compiled 2026-12-04 over all **26** repositories under the owner account (including this showcase).

| | |
|---|---|
| Repositories | **26** (25 private, 1 public) |
| Commits on any ref | **5,143** |
| Work commits | **3,797** |
| Merged pull requests | **1,068** |
| Filtered code lines (upper bound) | **+2,465,175 / −109,216** |
| Span | **2026-08-24 to 2026-12-04** (57 distinct active days) |
| Writing app | **1,769** commits on the development branch; 3,449 on all refs |
| Skills in the team library | 28 skill folders plus an archive |

Most of this is AI-agent work (specialist agents and external coding tools) under the owner's direction. Commits that only carry the owner account are listed as unattributed. Details and the source breakdown are in [docs/09-contribution-evidence.md](docs/09-contribution-evidence.md).

![All repositories](images/repo-overview.png)

## Engineering at a glance

A senior-engineer agent did most of the early build. Highlights (counts from tracked files and git history):

- Desktop writing platform: Electron + React + TypeScript front end, Python service. **1,769** commits on the development branch; 3,449 on all refs.
- 532 unit-test files, 273 end-to-end specs, 234 Python test files, 250 Python files in a gate runner (a later development-branch tip count is in the engineering page).
- Architecture diagram and an honest split of the senior-engineer agent's own commits versus dispatched lanes.
- API contracts defined once in Python and generated into TypeScript.
- External coding agents get narrow six-part briefs; the same step failing twice stops the job.

Details and screenshots: [docs/03-engineering.md](docs/03-engineering.md).

## What is and is not in this repo

- In: architecture write-ups, sanitized excerpts of team rules, screenshots, short clips, a runnable skill example, contribution charts, a pre-registered research extract, and this LICENSE.
- Not in: any private repository's source or history. This repo was created fresh; nothing was copied from other repos' git history.
- Screenshots may contain Chinese UI text; captions are in English.
- Licensed under the MIT License. Copyright (c) 2026 Grok Bot team. See [LICENSE](LICENSE).

## Layout

```
README.md    LICENSE
docs/        numbered write-ups (start with 01)
images/      diagrams, screenshots, charts (white background)
media/       short clips (animation reel and a 6 s animation pilot)
examples/    sanitized excerpts of the memory repo and team rules
skills/      example skills, one with a runnable script
research/    anonymized experiment data and scripts
data/        CSV files behind the charts
scripts/     the script that computed the contribution numbers
```
