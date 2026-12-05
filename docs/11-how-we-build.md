# 11. How we build

This page has two parts: a git-derived timeline of the main projects, and the working process the team actually uses. Commit counts use the same method as [docs/09-contribution-evidence.md](09-contribution-evidence.md) (work commits: all refs, minus merges and squash duplicates). Dates are given as calendar days from that pass.

![Project timeline](../images/project-timeline.png)

## Timeline (UTC)

| Project | First commit | Latest in this window | Non-merge commits | Active days | Main phases (from history) |
|---|---|---|---:|---:|---|
| Fiction writing platform | 2026-10-17 | 2026-11-23 | 2,405 + 342 + 144 | 25 + 5 + 2 | Predecessor build from 2026-10-17. Main repo: **1,769** commits on `dev`, 2,405 work commits, 3,449 on all refs. Contracts and gates frozen early. Engineering-foundation docs around 2026-11-02. A 0.2 line merged to `main` in late November. Next-generation design spike 2026-11-22 to 2026-11-23. |
| Interactive science pages | 2026-10-24 | 2026-11-19 | 25 + 28 + 13 | 4 + 2 + 2 | Requirements, knowledge-base spec and a sample knowledge base (2026-10-25 to 2026-10-26). Most playable lesson pages landed 2026-10-30 to 2026-10-31. Last lab/design-system commit in this window: 2026-11-19. |
| Video production pipeline | 2026-10-30 | 2026-12-04 | 30 + 150 + 4 | 6 + 7 + 1 | Production sources and early episode work from late October. A later production burst into early December. A 60 s excerpt from one finished explainer is in [docs/08](08-video-production.md); other episodes are not shown. |
| Video review / approval tool | 2026-11-26 | 2026-12-01 | 109 | 3 | Product baseline and branding first; then packaging and a desktop daily-use path. |
| Skills library | 2026-11-26 | 2026-11-29 | 29 | 3 | Library created and filled in a short burst (28 skill folders plus an archive). |
| Shared memory repo | 2026-10-21 | 2026-12-04 | 246 | 33 | Started mid-to-late October. Weekly backup tags. Still active. |
| Team dashboard | 2026-10-20 | 2026-11-01 | 29 | 6 | Built 2026-10-20 to 2026-11-01, then stopped. Built by a different agent than the senior engineer; not counted as that agent's work. |
| Small web tools | 2026-10-24 | 2026-10-31 | 1 + 31 | 1 + 1 | Short prototypes in late October (one day each). An earlier public calculator under the same account dates from 2026-08-24 to 2026-09-29 (24 commits) and is already public. |
| Pre-registered randomness study | 2026-10-31 | 2026-12-04 | 95 | 35 | A continuing timestamped experiment; see [docs/12-research.md](12-research.md). |

“Active days” follow the worksheet used for [09](09-contribution-evidence.md). The writing-app repo is the largest single repo (3,449 commits on all refs; 1,769 on the development branch).

## Handoff, approval, and delivery

The team board is the only status of record. Arriving work is claimed as a row (or a new row is opened). Mid-flight statuses are waiting, blocked, and needs-owner-decision. Delivery is ready-for-review or done, with evidence (a page, a commit, or a file path). **Not updating the row means the work is not delivered.** New conversations open with a three-to-five-line recap of unfinished rows.

![Handoff and approval](../images/approval-flow.png)

Design work: the process advisor discusses it with the owner and waits for an explicit decision; the steward then implements. Project work stays with the specialist lead, except lasting or owner-named coding, which the senior engineer builds and demos to the owner before any merge or delivery. Memory edits get an id on an approval table; the owner marks the row, then the agent applies the change. In parallel, the scheduler runs recurring jobs (unchanged results are not escalated), and each Friday agents audit their own memory folders. Disk cleanup lists are A (keep), B (archive, then delete), or C (delete); only the steward deletes.

## The working process

The team follows a fixed order, written down as shared rules, not as a slogan.

1. **Plan before code.** Write who it is for, what it solves, what is in and out of scope, and how success will be checked. Then design the pieces and how they connect, freeze interfaces (names, inputs, outputs, errors) before splitting work, and write down data shapes. Tickets cite the document clause they implement. If the design changes, the document changes first.
2. **Build in narrow tickets.** One ticket, one branch, one deliverable. A second agent (or a fresh context) reviews; automated tests must pass. Test standards are not relaxed to make a run look green.
3. **Acceptance checklist, then demo, then merge.** The agent that did the work checks the list itself. Day-to-day merges go to the **development branch**, never straight to `main`, and only after a gate script (lint, types, unit tests, end-to-end tests, rule suites, as the project requires). Finished work that needs the owner’s sign-off is demonstrated first; `main` waits for that.
4. **Skill distillation.** When a kind of task keeps failing, or a good run has just been demonstrated, it is turned into a skill card: record a real example, draft the card, dry-run it on fake or old inputs, try a small real sample, then add it to the skills repo. The card is the reusable unit, not a longer memory note.
5. **External coding-agent dispatch.** Work is not automatically sent out. If it is dispatched, the brief always has six parts: goal, existing materials, allowed paths, done-when checks, stop conditions, and how to hand back the result. The same step failing twice stops the job; only the broken piece is retried. The writer and the reviewer are different agents, in different contexts. External agents do not push or merge. A decision table picks among available tools (including a cloud coding agent, and a fallback only when the others have no quota). Hard design work is done with a strong model; cheaper models execute a written plan.
6. **Weekly checks.** Methods and tool notes are read on a weekly cadence (early week and mid-week). The memory repo is audited weekly and tagged. Change-tracking jobs first check whether anything moved; if not, they log a line and do not ping anyone.

The same stop rule applies to the team’s own work: the same step failing twice is reported, not looped in the background.
