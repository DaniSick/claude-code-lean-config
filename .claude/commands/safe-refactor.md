---
description: Refactor without changing behavior
argument-hint: "[target and goal]"
disable-model-invocation: true
---

Refactor $ARGUMENTS without changing observable behavior.

Run the tests that cover it first, so there is a baseline. Where the behavior you are about to move is untested, add characterization tests. Keep signatures, responses, events, and the point where authorization runs unchanged for every caller, and rerun the tests as you go.

If you find a bug, report it separately instead of fixing it inside the refactor. When the result touches shared or sensitive code, have `@reviewer` check the diff.

Report what changed structurally, with test results before and after.
