# coding-acceptance (English summary of the generic skill)

**Status: draft** (process card; not yet walked through end to end in an empty environment).

Use for writing code, running tests, and preparing a merge into a development branch. A separate review-only role has its own card and must not edit product code or decide merges.

## Three coding rules
- When the same class of mistake repeats, stop it with a type, lint rule, test, or check instead of writing another reminder.
- Do not optimize for the smallest diff; fix the root cause, because patches get copied.
- Keep project rules short; adversarial review is not a default step, spend quota on real testing first.

## Before you start
Read the project entry doc and the job's scope first. Change the design doc before the code. Before merging, review the change list and revert anything out of scope. Format only your own lines.

## Testing
- Every "done" needs output from this run; anything not run is labeled unverified.
- Never declare green from targeted tests alone; run the full suite before merge and after a batch of merges.
- End-to-end tests that start real services do not run in parallel and do not overlap with unit tests that start the same services.
- Check for orphaned processes on the project's ports first. Stop only processes this job started and can verify; record others, do not kill them.
- Copy evidence screenshots out of the test results folder right after the run, because it may be wiped per test.
- When fixing a failing test: change an expectation's *content* only if the owner set the new fact; if the UI changed, only the selector may change. Ask: "did the expectation just change selectors, or did it lower the bar?"
- Every score or measurement carries when it was taken. A score on an unmerged branch is not the state of the dev branch; passing mechanical checks is not "the product passed".

## Merge and hand-in
- Merge into the dev branch only after an independent re-check passes; do not touch the stable main branch without written agreement.
- Before merging: automated checks pass, relevant tests pass, no locked files touched, acceptance bar not loosened. **Green checks do not mean the product is right.**
- Failures identical to ones already on the dev branch must be stated, never reported as all green.
- Same operation fails twice: stop and report. A failed item stops only itself.
- Hand-in carries evidence: commands run with key output, commit id, pull request link. No evidence means not finished.
- Edit shared production scripts on a copy, verify in isolation, then replace atomically.
- Never modify real data or original demo samples; use copies.
