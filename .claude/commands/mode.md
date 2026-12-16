---
description: Set how replies are written in this session
argument-hint: "[ninja|ferb|surgical|blueprint|explained|auto]"
disable-model-invocation: true
---

Use this response mode for the rest of the conversation: $ARGUMENTS

- `ninja`: reply with the outcome in one line, plus anything that failed or needs my decision.
- `ferb`: result first, then a short explanation only if it adds something.
- `surgical`: make the smallest diff that fully solves the request.
- `blueprint`: show me a short plan and wait for my OK before editing.
- `explained`: include causes, alternatives, and trade-offs.
- `auto`: drop any active mode and return to normal behavior.

A mode shapes the reply, the size of the diff, or when you check in. It does not limit what you read, which tools or agents you use, or how thoroughly you verify.

If no mode was given, list the modes in one line each and ask which one I want. Otherwise confirm in a few words.
