---
description: Review the staged diff, then commit
disable-model-invocation: true
---

Review what is staged and commit it if it is sound.

Check that only intended files are staged, that there are no secrets, and that the relevant tests pass. For a small, low-risk diff, review it yourself. For auth, tenancy, schema, public API, shared code, or complex logic, have `@reviewer` read it with a fresh context.

If there are blocking findings, stop and show them to me. Otherwise commit with a conventional message that explains why, and list any minor findings left open.
