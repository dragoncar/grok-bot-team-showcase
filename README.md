> **Time-limited public showcase. Available for 3 days only.**
> **Available until: <DATE> (UTC)**

# Grok Bot team showcase

A personal team of **11 specialized Grok Bot agents**, run by one person (GitHub: [`dragoncar`](https://github.com/dragoncar)), that plans, builds, and ships real work: a desktop writing app, interactive science pages, video production, small web tools, and a shared skills library. This repo is a curated, sanitized look at how that team is organized and what it has produced. It contains no private repository contents.

![Team architecture](images/team-architecture.png)

## What to look at in 2 minutes

| If you want to see... | Open |
|---|---|
| How the agents split work and coordinate | [docs/01-team-and-coordination.md](docs/01-team-and-coordination.md) |
| The shared-memory design and sample rules | [docs/02-memory-repo-design.md](docs/02-memory-repo-design.md), [examples/memory-repo/](examples/memory-repo/) |
| A real desktop app built by agents (Electron + React + Python) | [docs/03-cat2-writing-platform.md](docs/03-cat2-writing-platform.md) |
| Interactive 3D science pages | [docs/04-interactive-science-pages.md](docs/04-interactive-science-pages.md) |
| Reusable skills the team wrote (with a runnable check) | [docs/05-skills.md](docs/05-skills.md), [skills/](skills/) |
| Small web tools and a character animation reel | [docs/06-mini-tools.md](docs/06-mini-tools.md), [docs/07-animation.md](docs/07-animation.md) |
| Video production pipeline, with stills | [docs/08-video-production.md](docs/08-video-production.md) |
| **Proof of sustained work** (commits, repos, charts) | [docs/09-contribution-evidence.md](docs/09-contribution-evidence.md) |

## Numbers (all computed from git history, UTC)

| | |
|---|---|
| Repositories under the account | **25** (24 private, 1 public) |
| Non-merge commits, all branches | **3,617** |
| Active period | **2026-08-24 to 2026-12-05** (59 distinct commit days) |
| Peak week | 1,164 commits (week of 2026-10-19) |
| Largest repo | desktop writing app, 2,221 commits over 26 active days |
| Skills in the team library | 28 skill folders plus an archive |

Most code in these repositories is written by AI agents (Grok Bot agents and external coding agents) under the owner's direction, with tests and gates deciding what gets merged. See [docs/09-contribution-evidence.md](docs/09-contribution-evidence.md) for method and caveats.

![All repositories](images/repo-overview.png)

## What is and is not in this repo

- In: architecture write-ups, sanitized excerpts of team rules, screenshots, one small animation clip, a runnable skill example, contribution charts and CSV data.
- Not in: any private repository's source or history. This repo was created fresh; nothing was copied from other repos' git history.
- Screenshots may contain Chinese UI text; captions are in English.

## Layout

```
README.md
docs/        numbered write-ups (start with 01)
images/      diagrams, screenshots, charts (white background)
media/       one short animation clip (about 1.6 MB)
examples/    sanitized excerpts of the memory repo and team rules
skills/      example skills, one with a runnable script
data/        CSV files behind the charts
scripts/     the script that computed the contribution numbers
```
