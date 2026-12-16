# Token Budget

What this configuration adds to the context, and how to measure it.

## What loads when

| Component | Loaded |
|-----------|--------|
| `~/.claude/CLAUDE.md` | Every session. HTML comments are stripped first. |
| Agent `name` and `description` | Every session |
| Agent body | In the agent's own context, when it runs |
| Command with `disable-model-invocation: true` | Only when you type it |
| Hook script, permissions, status line | Never |

## Current measurements

| Surface | 0.4.0 | Now |
|---------|------:|------:|
| `global/CLAUDE.md` | 4,532 | 793 |
| Agent and command descriptions | 956 | 194 |
| **Always in context** | **5,488** | **987** |
| Mean agent body | 1,654 | 389 |
| Mean command body | 830 | 270 |

Measured 2026-12-16 with `bash scripts/measure-tokens.sh`, using its characters / 3.5 estimate. Run `/context` in a session for what Claude Code really loaded.

Prompt caching makes repeated context cheaper, so the dollar saving is smaller than the token difference suggests. The attention cost is not cached: every instruction competes with the task.

## Where the larger savings are

The fixed footprint is the small part. Most tokens go to what a session does:

- 0.4.0 told Claude to ask for a response mode before substantial tasks, which added a round trip.
- `/sec-audit` could start up to six specialists that each re-read the same code. It now defaults to one pass, and splits by subsystem only when the target is too large.
- `/clear` between unrelated tasks, and `/effort` to match reasoning to the task, work better than prose asking Claude to think or read less.
- MCP servers and plugins you do not use can be disabled through `/mcp` and `/plugin`.

## Not measured

Total session cost has not been compared between 0.4.0 and later versions. The table shows the footprint, not the cost of completing a task.
