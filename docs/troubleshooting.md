# Troubleshooting

Start with `bash scripts/doctor.sh`. It checks the tools, the deployed files, and `settings.json`.

## An agent or command does not appear

Run `bash scripts/setup.sh --verify`. If a line says `MISSING` or `DIFFERS`, run `bash scripts/setup.sh` and restart the session.

Commands appear when you type `/`, but Claude does not see them and cannot start them. That is deliberate. See [usage](usage.md#workflows).

## The credential hook does not warn

Check that it is registered:

```bash
grep secret-scan ~/.claude/settings.json
```

The hook scans the repository in the session's current directory, so it does not cover `git -C other-repo commit` or `cd other-repo && git commit`. It looks for common patterns and will miss others.

## `--verify` shows `DIFFERS`

The deployed file does not match the repo. Either the repo changed, or you edited the copy in `~/.claude/`. Running `setup.sh` restores the repo version and backs up yours. For `CLAUDE.md`, keep your own rules between the `CES:PERSONAL` markers. They are preserved, although `--verify` then reports `DIFFERS` for that file.

## `settings.json` is invalid

```bash
python3 -m json.tool ~/.claude/settings.json
ls ~/.claude/backups/ces/settings/
```

Copy the latest good backup over `~/.claude/settings.json`.
