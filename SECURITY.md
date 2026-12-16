# Security policy

## Reporting a vulnerability

Please [report it privately](https://github.com/DaniSick/claude-code-lean-config/security/advisories/new) instead of opening an issue. Include the commit or version, the steps to reproduce it, and the impact you expect.

This is a personal project maintained in spare time. I aim to reply within a week.

## Supported versions

Only the latest release and `main` receive fixes.

## Scope

In scope:

- Scripts that run on your machine: `scripts/`, `hooks/`, and `statusline/`
- Permissions granted by `global/settings.json` and `global/profiles/`
- Prompts in `global/`, `agents/`, or `.claude/commands/` that could lead Claude to unsafe actions
- GitHub Actions workflows

Out of scope:

- Vulnerabilities in Claude Code itself, which go to Anthropic
- `docs/eval/`, which contains code that is vulnerable on purpose
- Gaps in the credential patterns. The hook is a best-effort warning, so a missed pattern is a normal bug.
