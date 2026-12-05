# routine-handoff (English summary of the generic skill)

Use when a scheduler (human or agent) must judge "is there anything worth handing over this run?" and pass it to the right colleague instead of pinging the owner every time.

**Core rule.** Change-tracking routines run a change check first. No change: log one line, notify nobody. Change: dig in, write the new value back to state, hand the result to the responsible agent. Routines that must produce output on schedule always write it. Results go to the responsible colleague, never straight to the owner.

## Steps per wake-up

1. Classify the routine (as its own handoff note says): *tracking* or *scheduled output*.
2. Tracking: read one cheap signal (a last-updated date, a status line, the latest post id, a file mtime, a git HEAD). Compare it to the value in the routine's state file. Equal: stop. Different: investigate, update state, hand over.
3. Scheduled output: always write the result, even if it looks similar to last time.
4. Hand over to the responsible colleague; mark it priority only if they must act or are waiting on it. If the routine is "wake only", send only the wake note.
5. Failure: log it truthfully. **Same operation fails twice: stop** and report to the scheduler's owner. Do not try a third time or change steps to get around it.
6. Always log a row (date, routine, result, one-line summary, output location, handed over or not).

## Runnable check

```
python3 check_handoff.py
```

Prints `PASS` for four scenarios (no change sends nothing; change writes a handoff note; scheduled output always writes; second consecutive failure stops) and exits 0. No network, no messages. Sample inputs are in `examples/`.

Verified 2026-11-26 in a fresh empty directory (4 of 4 passed); re-run for this showcase on 2026-12-05 UTC with the same result.
