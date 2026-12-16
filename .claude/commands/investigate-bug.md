---
description: Find the root cause of a bug and fix it
argument-hint: "[symptom or reproduction steps]"
disable-model-invocation: true
---

Investigate this bug: $ARGUMENTS

Reproduce it first if the environment allows, ideally as a failing test. Trace back from the symptom to the place where the state first goes wrong, and confirm the cause with evidence before fixing it. Check whether the same mistake exists elsewhere, and why the existing tests missed it.

Then fix the cause with the smallest change that resolves it, and show the reproduction passing. If the fix needs a contract or schema change, stop and propose it instead.

Report the cause, the fix, how you verified it, and anything else the change could affect.
