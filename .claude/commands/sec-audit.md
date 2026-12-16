---
description: Full security audit of a module or feature
argument-hint: "[path or component]"
disable-model-invocation: true
---

Run a full security audit of $ARGUMENTS.

First map the attack surface: entry points, who can reach them, sensitive operations, and trust boundaries. Then choose the approach by size. One `@security` pass over the whole target is usually best, because the worst flaws tend to live between components. For a target too large for one pass, run several `@security` agents in parallel, split by subsystem, and give each one the surface map.

Verify serious findings in the code yourself before reporting them. Then look at all the findings together for chains, where one supplies what another needs.

Report the overall risk and what to fix first, then findings and chains by severity with `file:line`, exploit path, fix, and confirmed or suspected. End with what was examined and found sound, and what was not covered or needs dynamic testing. Do not change code unless I ask.
