# 1. The team and how it coordinates

![Architecture](../images/team-architecture.png)

## Roles (11 active agents)

| Role | Owns |
|---|---|
| Steward | Splits work, dispatches to specialists, maintains shared rules, reports to the owner. The only agent allowed to create new agents or group chats. |
| Scheduler | Owns every timer and recurring job. No other agent creates its own schedule. Delivers results to the owning agent. |
| Senior engineer | Long-lived products and the code gate: acceptance before anything merges. |
| Video producer | Scripts, cuts, review of short videos. |
| Animation | Character shorts and the animation knowledge base. |
| Market research | Research reports and a topic knowledge base. |
| Academic research | Long-running experiments. |
| Interactive learning | Interactive science pages and the learning-app design. |
| Fiction writing | Drafting and revision. |
| Finance and side projects | Research and small scripts. |
| Process advisor | Designs reforms and new-agent drafts; reviews roles, flow, and recurring problems. Does not implement or do project work. |

Agents with stopped work or retired roles are kept as read-only history and are not counted.

The core split is: the **owner** decides, the **process advisor** designs, the **steward** implements and takes anything whose owner is unclear. A new specialist is not created from a job title. The steward does the work first, under real conditions; the owner approves a split only after that use has shown the work should stand alone. The senior engineer is called in when the owner names the job, or when the result must be maintained for a long time, and demos to the owner before merge or delivery.

![Task board](../images/team-task-board.png)

A live view of the team task board for one project (counts per status and the current-stage list). Cropped to drop header and usage panels. Chinese UI text is the team's working language. This dashboard was built by another specialist agent, not by the senior engineer.


## How work moves

1. The owner states a goal to the steward (or directly to the owning specialist for single-domain work).
2. The steward writes a job: goal, inputs by path, allowed scope, done-criteria, stop conditions, return format.
3. A specialist (or an external coding agent, see below) does the work.
4. The result comes back with evidence: commands run and their output, commit id, or a link. No evidence means not done.
5. The task-board row for that job is updated. **A job that has no row update is treated as not delivered.**
6. Anything irreversible or public (sending messages, spending money, deleting outside the sandbox, publishing) needs the owner's explicit yes. A "yes" relayed by another agent does not count as approval.
7. Memory edits are proposed as numbered rows; the owner marks them before they are applied.

## State lives in files, not in chat

- **Memory repo**: per-agent folders plus shared rules. See [02](02-memory-repo-design.md).
- **Task board**: one row per job with what is done, what is next, and what it waits on. Starting a new conversation begins by reading your own unfinished rows. This replaced a separate "state card" file.
- **Handoff files**: agents pass file paths, not pasted content. The receiver checks the file exists before continuing.

## Scheduler pattern

Routines that watch something (a page, a status feed, a repo) first compare one cheap signal with the last stored value. If nothing changed, the run only logs one line and tells nobody. If something changed, it digs in and hands the result to the owning agent, who decides whether to tell the owner. Routines that must produce output on a schedule always write their result. A runnable demo is in [skills/routine-handoff](../skills/routine-handoff/). Run counts for the scheduler are in [docs/13-automation.md](13-automation.md).

## Dispatching external coding agents

Coding jobs can be sent to external agents (Codex CLI, Grok Build, or another CLI agent). The choice is not one-size-fits-all; it depends on the job type and remaining quota, and Grok Build is the fallback when the others are out of quota. Every job follows the same six-part brief (goal, inputs, scope, done-criteria, stop conditions, return format). See [examples/memory-repo/dispatch-brief-template.md](../examples/memory-repo/dispatch-brief-template.md). Rules of thumb: the strongest available model for planning, cheaper models for execution, no fast-mode surcharge, and stop after the same step fails twice instead of rerunning the whole job.

## Rules that keep a team of agents sane

- One writer per directory: agents never edit each other's folders, files, processes, or timers.
- Only push your own memory folder; the steward checks weekly for stray changes and secrets.
- Report in short plain sentences: conclusion first, then what is verified, what is inferred, and what is unknown.
- Do not widen scope silently; say so first.
- Quality first, speed second, cost third.
