# Repository instructions

Source of a personal Claude Code configuration. `scripts/setup.sh` deploys it to `~/.claude/`.

- Edit the source here (`global/`, `agents/`, `.claude/commands/`, `hooks/`, `statusline/`), never the deployed copy.
- Run `bash scripts/test.sh`, `bash tests/test-hook.sh`, and `bash tests/test-frontmatter.sh`. `test.sh` also checks that `~/.claude/` matches the source, so run `bash scripts/setup.sh` first.
- Before adding a rule, agent, or command, read the design principles in `docs/architecture.md`. The default answer is not to add it.
- `CES_*` variables, the `CES:PERSONAL` markers, and `~/.claude/backups/ces/` keep the project's old initials, because existing installs depend on them.
- `docs/eval/` contains code that is vulnerable on purpose. Do not fix it. Files in `docs/eval/runs/` are raw results and are not edited.
- Record user-visible changes in `CHANGELOG.md`.
