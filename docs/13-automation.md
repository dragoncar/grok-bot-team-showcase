# 13. Scheduler

The **scheduler** owns every timer. It does not message the owner with routine results. Change-tracking jobs first read one cheap value and compare it with a local state file; if nothing changed, the agent writes one log line, notifies nobody, and stops. If something changed, or the job must produce an output every time, it hands a short message to the responsible agent, which reports to the owner. Failures that must be reported take the same path.

Figures below are from that agent’s own compilation, window **2026-10-30 to 2026-12-05 UTC** (compiled 2026-12-05 03:16 UTC). Categories only; routine titles, account names, and internal ids are omitted.

![Routine runs](../images/automation-routine-runs.png)

## Headline figures

| Scope | Routines | Recorded runs | Successful | Failed | Success rate |
|---|---:|---:|---:|---:|---|
| Current routines | 7 (5 active, 2 paused) | 115 | 109 | 6 | 109/115 (**95%**) |
| Current 7 plus 16 retired routines | 23 | 196 | 188 | 8 | 188/196 (**96%**) |
| Same, plus short-lived jobs that appear only in logs | 23 official, plus 6 log-only jobs | 210 | 202 | 8 | 202/210 (96%) |

A run is **successful** when the procedure finished and an outcome was recorded (including “no change,” which is logged only and sent to nobody). A run is **failed** when a record or log marks it failed or blocked (the intended work did not finish). This is not a platform session-success rate.

## Current seven, by category

| Category | State | Recorded runs | Successful |
|---|---|---:|---:|
| Daily web/social monitor | 1 active | 1 | 1 |
| Weekly cleanup | 1 active | 6 | 6 |
| Scheduled data experiment | 1 active | 75 | 70 |
| Nightly wake-up or reminder for another agent | 1 active | 22 | 21 |
| Weekly overdue-task check | 1 active | 2 | 2 |
| Weekly tracking or digest | 2 paused | 9 | 9 |
| **Current 7 total** | **5 active, 2 paused** | **115** | **109** |

The 16 retired routines (81 recorded runs, 79 successful) cover older monitors, a retired inbox digest, billing reminders, product-spec tracking, catalog and practice digests, temporary patrols, and one-time checks. Six further short-lived jobs appear in the logs but not on the official retired list (14 runs, all successful); they are in the 210-run line only, not in the 16.

## Not counted

These gaps are left open; they were not estimated:

- Platform APIs that list routines and each platform run result were not available in the compilation session, so official platform fire counts and platform-level success rates are **not tracked**.
- After 2026-12-02, two paused routines were handed to another runner. Any runs by that other runner are **not tracked**.
- A missed schedule with no row in any available log is **not estimated** (for example, two mid-November nights of the nightly wake-up routine).
- A cleanup history entry from 2026-10-23 predates this operator and is excluded from the window.

Where two logs disagree, the compilation used a stated union or the more complete source and noted it; those details stay in the operator’s worksheet, not in this page.
