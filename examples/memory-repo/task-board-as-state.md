# Task board as the state card (translated summary)

Decision: do **not** keep a separate state file per agent. Use one task board with one row per job as the working-state card for every agent.

- Claim a job by creating or taking its row.
- Whenever state changes, update your own row: **done so far, next step, waiting on whom**.
- Hand in by moving the row to "to verify" or "done" and attaching evidence (link, commit id, or file path), one per line.
- **No row update means not delivered.**
- Starting a new conversation: first read your own unfinished rows, then open with three to five lines saying where you left off and what you are waiting for.
- A weekly read-only check lists rows untouched for more than seven days (including "waiting" and "needs decision") and sends the list to the steward. It does not edit rows or nudge anyone.
- Only the progress source of truth is the board; agents write short milestone logs elsewhere for process only.

Why: switching conversations used to lose working state and take a long time to recover. Putting state in the board makes any fresh session resumable.
