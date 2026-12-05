# 3. Engineering

The engineering work is the largest part of this account's history: the writing app alone has **1,769** commits on its development branch (2,405 work commits, 3,449 on all refs), plus 342 work commits in its predecessor and 144 in a next-generation spike. Almost all of it was written by AI agents. **A senior-engineer agent led the early build and did the largest share of that work**: dispatching coding lanes, writing tickets, reviewing, and gating merges into the development branch, and also writing code and documentation directly. The sections below show the main product, an architecture picture, and an honest split of what that agent can and cannot claim.

## 3.1 Desktop writing platform ("cat2")

A desktop application for long-form fiction writing, built almost entirely by agents. The repo is private; this page describes the engineering and shows UI screenshots.

| | |
|---|---|
| Stack | Electron + React + TypeScript front end, Python "brain" service, SQLite via Drizzle, CodeMirror-based editor |
| History | **1,769** commits on the development branch; 2,405 work commits and 3,449 on all refs (about 2026-10-20 to 2026-11-20), plus 342 work commits in its predecessor repo and 144 in a next-generation prototype repo |
| Tests | 532 unit-test files, 273 end-to-end specs (Playwright), 234 Python test files |
| Quality gates | 250 Python files under a `rulers/` gate runner (contract, facts, retrieval, search, identity, learning, store, ...) |

(The table counts are tracked files at the tip of the default branch, UTC git totals as in [09](09-contribution-evidence.md). A later count at the development-branch tip, from the senior-engineer's worksheet, found 533 unit-test files, 273 end-to-end specs, 267 Python rule/test files, 40 typed IPC domains, and about 524k filtered lines of TypeScript/Python including tests. The two counts use different branch tips and filters; neither is adjusted to match the other.)

## Architecture

![Architecture](../images/cat2-architecture.png)

The desktop shell (React renderer, a typed preload bridge, Electron main process, SQLite) talks to a Python brain over HTTP on 127.0.0.1 only. All intelligence lives in the brain, so another front end can be added later without rewriting the checks. Facts that code can compute (age, calendar, life and death, numbers, timeline) are computed in code; a model is only asked small questions and must quote the manuscript. Book files stay plain; a hidden per-book folder holds indexes and append-only judgment logs; backups run before every update. Secrets stay in the main process. Provider adapters (including a fake local service for tests) are the only place that may call an external model.


```
Electron main process  <-- IPC -->  React renderer (editor, panels, floats)
        |
        +-- local HTTP API (127.0.0.1 only) --> Python core
                                                 api/  routes: agent, check, facts, find,
                                                       identity, learning, narrative, storage
                                                 documents, entities, facts, narrative,
                                                 retrieval, search, checking, conversations,
                                                 skillcards, providers, backup, oplog ...
contracts/  single source of API models -> generated TypeScript types (no hand-copied types)
rulers/     gate runner: contract, facts, retrieval, search, identity, store, learning ...
```

Things worth noticing as engineering:

- **Contract-first.** API models live in one Python place and TypeScript types are generated from them, so front end and back end cannot drift silently.
- **Gates, not reminders.** When a class of mistake repeats, it becomes a type, lint rule, test, or gate script instead of a longer instruction.
- **A fake local service** lets the UI be tested without a real model.
- **Provider layer** abstracts model providers; agent features (inline AI actions, a "ask the story notes" panel that cites sources) sit on top of retrieval over the user's own documents.
- **Windows packaging** with a bundled Python core and a license generator.


## What the senior-engineer agent actually did

These figures are from that agent's own git worksheet (Pacific Time in the worksheet; calendar days can differ by one from the UTC tables above). They are **not** added into one grand total.

- **Wrote under its own name:** 54 direct commits, 6,878 filtered lines of code and about 17,000 lines of documentation. The most visible block is the engineering-foundation documentation on 2026-11-02 (system design, interface conventions, data and test cadence, a short agent entry file), plus diagnosis notes.
- **Owned branches, mixed authorship:** 129 commits on pull-request branches in the agent's own namespace (89 merged pull requests). Those branches were under the agent's control, but **git cannot split the agent's own typing from code produced by lanes the agent launched**.
- **Dispatched, reviewed, and merged — not hand-written:** 937 lane-authored commits in the first days of the rebuild (2026-10-22 to 2026-10-25 Pacific Time). That is orchestration, review, and merging, not hands-on code. Line counts on this bucket are an **upper bound** (rebased or cherry-picked copies can be counted more than once).
- **Not claimed:** 1,245 other commits with no agent name (including later sessions by other agents); work after the agent stood down at 2026-11-11 02:31 UTC (2026-11-10 18:31 PST), when 602 further development-branch commits continued through 2026-11-21; and a team dashboard built by a different agent.

The agent also wrote tickets and acceptance criteria and ran a local pre-merge gate before merges into `dev` only, never `main`. Git cannot prove who clicked merge (all merges go through one owner account).

A one-day calculator prototype and two unreleased phone mini-tool prototypes were reviewed or specified by this agent; no product-quality code from those trials is claimed here, and their screenshots are not included.

## Screenshots

Base component gallery in three themes (light, dark, sepia). Chinese UI text is visible; it is the product's default language.

| Light | Dark | Sepia |
|---|---|---|
| ![light](../images/cat2-ui-light.png) | ![dark](../images/cat2-ui-dark.png) | ![sepia](../images/cat2-ui-sepia.png) |
