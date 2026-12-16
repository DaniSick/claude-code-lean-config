# Configuration

## How `settings.json` is merged

`setup.sh` adds three things to `~/.claude/settings.json` and leaves every other key as it is:

| Key | Rule |
|-----|------|
| `hooks` | Adds missing entries, matched by command. Never removes any. |
| `statusLine` | Set only if you have none, or if the current one is from this repo. |
| `permissions.allow` | Adds entries from the profiles you choose. Never removes any. |

The source is [`global/settings.json`](../global/settings.json).

## Permissions

The base configuration adds none. Claude Code already runs read-only commands such as `ls`, `grep`, and `git status` in your working directories without asking ([permissions docs](https://code.claude.com/docs/en/permissions)).

Stack profiles add test, lint, and inspection commands:

```bash
bash scripts/setup.sh --profile php-laravel,node
```

Available: `php-laravel`, `node`, `python`, `go`, `rust`. Read the file in [`global/profiles/`](../global/profiles) before applying one, because test and build commands run code from the project. To add a profile, create a JSON file there with a `permissions.allow` list.

Take care with wildcards. `*` matches any text, so `Bash(git branch*)` also approves `git branch -D main`.

## Hooks

| Event | Command | Purpose |
|-------|---------|---------|
| `PreToolUse` on Bash | `secret-scan.py` | Warns when a `git commit` may include a credential |
| `PreToolUse` | `touch ~/.ces-working` | Lights the banner while Claude works |
| `Stop` | `rm -f ~/.ces-working` | Turns it off |

`secret-scan.py` reads the staged diff. If the same command also stages files, as in `git add . && git commit` or `git commit -am`, it reads the working tree too. It names the file and the kind of match, never the value. It does not block the commit.

## Personal rules

Add them between the `CES:PERSONAL` markers in `~/.claude/CLAUDE.md`. Updates preserve that block. Rules for a single project belong in that project's `CLAUDE.md`.
