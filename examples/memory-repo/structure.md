# Memory repo structure (sanitized)

```
memory-repo/
  README.md         read first: 3 things to open at the start of any job
  INDEX.md          member list, who owns which project, directory map, decisions history
  HANDOFF.md        handoff-by-file convention
  RESTORE.md        restore procedure (no scheduled drills)
  agents/
    steward/        README.md, MEMORY.md, guides, research notes
    scheduler/      README.md, MEMORY.md, routine list, per-routine handoff files
    engineer/       README.md, MEMORY.md, experience notes
    video/          README.md, MEMORY.md, process and review notes
    animation/      README.md, MEMORY.md, animation know-how
    research/       README.md, research rules, tracking files
    ...             (11 active agents; retired agents stay as read-only history)
  shared-rules/
    hard-rules.md           the one authoritative rules file
    task-board.md           how to claim and close jobs
    roles-and-projects.md   agent <-> project table (many-to-many)
    external-dispatch.md    which external coding agent to use for which job
    brief-template.md       six-part job brief
    push-your-own-folder.md
    engineering-basics.md
```

Read order for any agent starting work: its own built-in memory, then this repo (pull first, then `agents/<self>/`), then the project's own files. Asking the steward for memory contents is not allowed; the repo is the place.
