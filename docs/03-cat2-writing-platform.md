# 3. Desktop writing platform ("cat2")

A desktop application for long-form fiction writing, built almost entirely by agents. The repo is private; this page describes the engineering and shows UI screenshots.

| | |
|---|---|
| Stack | Electron + React + TypeScript front end, Python "brain" service, SQLite via Drizzle, CodeMirror-based editor |
| History | 2,221 commits over 26 active days (2026-10-21 to 2026-11-21 UTC), plus 342 commits in its predecessor repo and 144 in a next-generation prototype repo |
| Tests | 532 unit-test files, 273 end-to-end specs (Playwright), 234 Python test files |
| Quality gates | 250 Python files under a `rulers/` gate runner (contract, facts, retrieval, search, identity, learning, store, ...) |

(Counts are tracked files at the tip of the default branch.)

## Architecture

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

## Screenshots

Base component gallery in three themes (light, dark, sepia). Chinese UI text is visible; it is the product's default language.

| Light | Dark | Sepia |
|---|---|---|
| ![light](../images/cat2-ui-light.png) | ![dark](../images/cat2-ui-dark.png) | ![sepia](../images/cat2-ui-sepia.png) |
