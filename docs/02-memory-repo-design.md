# 2. Shared memory repo design

The team's long-term memory is one private Git repository with one folder per agent, plus a folder of rules everyone follows. It doubles as a backup: if the working machine is reset, the repo restores everything.

## Structure (sanitized)

See [examples/memory-repo/structure.md](../examples/memory-repo/structure.md).

```
memory-repo/
  README.md          entry: what to read first, principles
  INDEX.md           who owns what, where things live, past decisions
  HANDOFF.md         how agents hand work to each other (files, not chat)
  RESTORE.md         how to rebuild memory if the machine is lost
  agents/<role>/     README.md (entry) + MEMORY.md (durable rules) + notes
  shared-rules/      hard rules, task-board rules, dispatch method, brief template
```

## Design principles

1. **The repo is the source of truth.** Agents read it (or the local copy) instead of relying on chat history.
2. **Only durable rules are stored.** No quota percentages, balances, one-off progress, or "nothing new" patrol results.
3. **No secrets, ever.** No keys, tokens, passwords, cookies, or private keys. A scan runs before every push.
4. **One folder per agent; each agent pushes only its own.** The steward audits weekly.
5. **Handoff by file path.** Messages carry paths, the receiver confirms the file exists.
6. **New rules carry date and source**, and say which older rule they replace. Conflicts are checked before adding, because more memory is not the same as more accurate memory.
7. **Weekly backup tag** when something changed.

## Excerpts

- [structure.md](../examples/memory-repo/structure.md): the folder map.
- [hard-rules-summary.md](../examples/memory-repo/hard-rules-summary.md): ten one-line rules every agent reads first.
- [task-board-as-state.md](../examples/memory-repo/task-board-as-state.md): how the task board replaces a state file.
- [handoff-and-push-rules.md](../examples/memory-repo/handoff-and-push-rules.md): handoff files and "push only your own folder".
- [dispatch-brief-template.md](../examples/memory-repo/dispatch-brief-template.md): the six-part brief for external coding agents.

All excerpts are re-written in English and contain no personal facts.
