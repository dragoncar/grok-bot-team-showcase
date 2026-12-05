# Handoff and push rules (translated summary)

## Handoff by file
- Put the deliverable in a handoff folder or the receiver's directory. Send only the path.
- The receiver confirms the file exists before continuing.
- Handoff files carry no secrets and no private message text.

## Push only your own folder
- Each agent commits and pushes only `agents/<self>/`.
- Before pushing, run a secret scan over the working tree:
  `rg -n -i 'api[_-]?key|secret|token|password|Bearer |sk-|AKIA|BEGIN (RSA |OPENSSH )?PRIVATE' .`
  A real hit means delete it and recommit; never push.
- Tool inventories record **paths** to credential files, never their contents.
- When several agents must edit the repo at once, the steward schedules them (one at a time, or separate worktrees) to avoid collisions.
- Never reset, stash, or clean the shared working copy.
- The steward audits weekly: secrets, out-of-bounds edits, stale drafts, and tags a weekly backup when something changed.
