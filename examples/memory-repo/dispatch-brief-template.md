# External coding agent: six-part job brief (translated adaptation)

Every brief has these six blocks. Two optional ones are added when needed.

1. **Goal**: one sentence naming the deliverable, plus one sentence saying why and for whom.
2. **Existing material**: point to paths, do not paste full text; list facts already verified so they are not rechecked.
3. **Scope**: exactly which paths may be changed, and which must not be touched.
4. **Done criteria**: runnable pass/fail checks, with command output pasted back; if it cannot be run, say how to self-check.
5. **Stop conditions**: finished, hit the limit, or blocked, one line each; stop when the same step fails twice.
6. **Return format**: conclusion first; verified, inferred, and unknown listed separately; unverified items listed on their own.

Optional: **Already decided** (so the agent does not reopen it) and **You may do without asking**.

Style for cheap executor models: one deliverable per job, numbered steps, an output sample, absolute paths, a self-check list, an explicit stop sentence. Control thinking effort through the tool's parameter, not with "think hard" in the prompt.

Choosing the agent: by job type and remaining quota, not by a fixed split. The cloud-based agent is the fallback only when the others are out of quota.
