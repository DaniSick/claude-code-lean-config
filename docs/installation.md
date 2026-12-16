# Installation

## Requirements

- Claude Code (tested with 2.1.350)
- Linux, macOS, or WSL2
- `git`, `bash`, and `python3` 3.9 or later
- bash 4 or later for `setup.sh --init` and the test suite. macOS ships bash 3.2, so install a newer one with `brew install bash coreutils`.

## Install

```bash
git clone https://github.com/DaniSick/claude-code-lean-config.git
cd claude-code-lean-config
bash scripts/doctor.sh          # check the environment
bash scripts/setup.sh --init    # choose stack profiles and theme, then deploy
bash scripts/setup.sh --verify  # every line should say OK
```

Skip `--init` for a plain install. Other options: `--profile node,python`, `--theme ice`, `--banner small`, and `--help`.

Restart any open Claude Code session afterwards.

## What it changes

| Target | Behavior |
|--------|----------|
| `~/.claude/CLAUDE.md` | Replaced. Text between the `CES:PERSONAL` markers is kept on later updates. |
| `~/.claude/agents/`, `commands/`, `hooks/`, `statusline/` | Files from this repo are added or updated. Your own files stay, unless one has the same name. |
| `~/.claude/settings.json` | Hooks, the status line, and profile permissions are added. Nothing of yours is removed, and an existing status line is left alone. |

Anything replaced is first copied to `~/.claude/backups/ces/` with a timestamp. If you already have a `CLAUDE.md`, copy the parts you want from the backup into the `CES:PERSONAL` block.

## Update

```bash
git pull
bash scripts/setup.sh
```

Agents and commands that were removed from the repo are also removed from `~/.claude/`, after a backup.

### From 0.4.0 or earlier

The repository was called `claude-engineering-system`. GitHub redirects the old URL, but it is better to update your remote:

```bash
git remote set-url origin https://github.com/DaniSick/claude-code-lean-config.git
```

Earlier versions also added permissions that are no longer needed, and the installer never removes permissions. Consider deleting `Bash(git branch*)` and `Bash(git remote*)` from `~/.claude/settings.json`, because they also approve commands such as `git branch -D`.

## Uninstall

```bash
bash scripts/uninstall.sh --dry-run   # preview
bash scripts/uninstall.sh             # remove managed files
bash scripts/uninstall.sh --restore   # restore the latest backup of each file instead
```

Backups are kept.

## WSL2

Install Claude Code inside Linux. If `claude` resolves to a Windows `.exe`, it may be a different version from the one in your Linux home. Check with `type -a claude`.
