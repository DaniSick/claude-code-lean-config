---
description: Audit a module before changing it
argument-hint: "[path or module]"
disable-model-invocation: true
---

Audit $ARGUMENTS ahead of significant changes. I want to know what is safe to change, what needs care, and what is already broken.

Cover the dimensions that matter for this module: correctness, security, performance, structure, and whether its tests would catch a regression. Read it directly if it is small. If it is large enough for separate passes to pay off, run `@security`, `@performance`, `@architect`, or `@test-quality` in parallel on the dimensions that apply.

Report findings by severity with `file:line`, separating confirmed from suspected, then the risks of changing the module. Do not edit anything yet.
