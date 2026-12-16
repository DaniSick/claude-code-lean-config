# Usage

## Agents

| Agent | Purpose |
|-------|---------|
| `@security` | Security audit of a module, endpoint, or flow |
| `@reviewer` | Fresh-context review of a diff |
| `@performance` | Slow endpoints, queries, jobs, memory |
| `@architect` | Structure, coupling, change impact |
| `@test-quality` | Whether tests would catch a real defect |

Their file editing tools are disabled through `disallowedTools`. They keep Bash, so they can run tests, `EXPLAIN`, or a dependency audit.

Use an agent when you want an unbiased second look, when work can run in parallel, or when the search would fill the main conversation. For anything else, asking directly is cheaper, because an agent starts without your context.

## Workflows

| Command | Purpose |
|---------|---------|
| `/architecture [idea]` | Explore architecture and scope options before building |
| `/sec-audit [path]` | Full security audit |
| `/audit-module [path]` | What is safe to change in a module |
| `/investigate-bug [symptom]` | Root cause, fix, and verification |
| `/safe-refactor [target]` | Refactor without changing behavior |
| `/pre-commit-review` | Review the staged diff, then commit |
| `/ui-review [page]` | Review and improve an interface |
| `/mode [name]` | How replies are written in this session |

They set `disable-model-invocation: true`, so only you can start them and they use no context until then. Remove that line from a command if you want Claude to start it on its own.

For a default response style, add a line such as `Keep replies short: result first.` between the `CES:PERSONAL` markers in `~/.claude/CLAUDE.md`.

## Hook

`secret-scan.py` runs as a `PreToolUse` hook before `git commit` executes. It scans the staged diff for credential-like patterns:

- `password`, `passwd`, `secret`, `api_key`, `access_token` assigned to a non-trivial value
- Bearer tokens
- AWS key prefixes (`AKIA`, `ASIA`)

If a pattern matches, Claude Code displays a warning message. The hook is non-blocking — the commit proceeds regardless.

The hook must be deployed (`bash scripts/setup.sh`) and the hook configuration must be present in `~/.claude/settings.json` (added automatically by the installer).

## Project setup

Copy the template to a project and fill in the details:

```bash
cp ~/claude-code-lean-config/templates/project-CLAUDE.md ~/your-project/CLAUDE.md
```

Fill in only what Claude could not find by reading the repository: commands that are not obvious, decisions and their reasons, and places where the code misleads. Keep it under 200 lines. Put procedures in a project skill, and rules for one part of the code in `.claude/rules/` with a `paths` field.
