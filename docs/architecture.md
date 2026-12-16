# Architecture

## Two-layer model

1. **Global layer** (`~/.claude/`) — personal engineering conventions, agents, skills, hooks, and settings that apply to every Claude Code session regardless of project. This repository manages the global layer.

2. **Project layer** (`.claude/` in each project) — project-specific context, tech stack, commands, and local settings. Each project manages its own project layer.

## Directory mapping

| Repo path | Deployed to | Managed by |
|-----------|------------|------------|
| `global/CLAUDE.md` | `~/.claude/CLAUDE.md` | `setup.sh` direct copy |
| `agents/*.md` | `~/.claude/agents/*.md` | `setup.sh` direct copy |
| `.claude/commands/*.md` | `~/.claude/commands/*.md` | `setup.sh` direct copy |
| `hooks/*.py`, `hooks/*.sh` | `~/.claude/hooks/` | `setup.sh` direct copy |
| `global/settings.json` | merged into `~/.claude/settings.json` | `setup.sh` additive merge |

## Design principles

1. **State goals and constraints, not method.** Anthropic's guidance is that "smarter models require less prescriptive engineering" ([context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
2. **Every component has to earn its place.** Each one "encodes an assumption about what the model can't do on its own", and those assumptions "can quickly go stale as models improve" ([harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps)). The same article shows that some structure still pays off, such as independent evaluation, so this is pruning and not removal. `@reviewer` stays for that reason.
3. **Keep the permanent context small.** `CLAUDE.md` holds only what Claude cannot learn from the repo. The [memory docs](https://code.claude.com/docs/en/memory) recommend under 200 lines and note that longer files reduce adherence.
4. **Enforce with configuration, not emphasis.** A guarantee belongs in a hook, a permission, or `disallowedTools`.
5. **Do not rebuild what Claude Code ships.** Plan mode, `/effort`, `/code-review`, and the Explore agent already exist.

Before adding a rule, name the failure it prevents and check that it still happens without the rule.

## Installer design

`scripts/setup.sh` is idempotent: it compares sha256 checksums and skips files that haven't changed. When a file does change, it backs up the existing deployed version before overwriting.

Agents and commands that were removed from the repo are also removed from `~/.claude/`, after a backup. Only files listed in the manifest qualify, so files you added yourself are never touched.

For `settings.json`, a direct copy would overwrite personal preferences. Instead, the installer does an additive merge of the two sections it manages (`permissions.allow` and `hooks`), leaving all other keys untouched.

## Agent design

Agents exist to provide a separate context: an unbiased view, or a long search that stays out of the main conversation. File editing tools are disabled in frontmatter. Bash stays available, because an agent that cannot run the tests can only guess. Bash could still modify files, so this prevents accidents and is not a sandbox.

There is one security agent. The earlier six specialists split a target by vulnerability class, while the most serious flaws tend to cross those classes.

## Workflow design

A command states the goal, the constraints, and what to report. It leaves the steps to the model, and the user decides when to start it.

## Hook design

Hooks are Python scripts that run before or after tool invocations. The protocol:
- Claude Code invokes the script with tool data as JSON on stdin
- The script exits 0 silently when there is nothing to report
- The script prints `{"systemMessage": "..."}` to stdout when reporting
- Hooks must never block — exit 0 regardless of outcome

The current hook (`secret-scan.py`) is a `PreToolUse` hook on `Bash` that warns before `git commit` if the staged diff contains credential-like patterns.

## Settings management

`global/settings.json` contains only what this system manages:
- `permissions.allow`: a list of auto-approved command patterns
- `hooks`: hook event configuration referencing `~/.claude/hooks/`

Personal preferences (`theme`, `model`, `includeCoAuthoredBy`) belong in `~/.claude/settings.json` only and are not tracked in this repository.

## What this system does not manage

- **Project CLAUDE.md files**: each project defines its own using the provided template
- **MCP server configuration**: connection credentials are environment-specific
- **Credentials or secrets**: never tracked in this repository
- **Claude Code marketplace skills** (`~/.claude/skills/synced/`): synchronized by Claude Code itself
