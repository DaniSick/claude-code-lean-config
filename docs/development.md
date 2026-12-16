# Development

## Running tests

```bash
bash scripts/test.sh
```

Tests cover:

- JSON validity of all JSON files
- Frontmatter requirements for agents and commands
- No hardcoded credentials in tracked files
- Hook script behavior (silent on non-matching input, graceful on bad input)
- Deployment verification (deployed files match source)

## Adding an agent

1. Create `agents/<name>.md` with the required frontmatter:

```markdown
---
name: <name>
description: What it does and when to use it (loaded every session, so keep it short)
disallowedTools: Edit, Write, NotebookEdit
---

Goal, what is easy to miss, and what to report.
```

1. Run `bash scripts/setup.sh` to deploy to `~/.claude/agents/`.

Agents in this repo analyze and report. Disable the editing tools in frontmatter and leave Bash available for tests.

## Adding a skill

1. Create `.claude/commands/<name>.md` with the required frontmatter:

```markdown
---
description: One-line description
argument-hint: "[target]"
disable-model-invocation: true
---

Goal with $ARGUMENTS, constraints, and what to report.
```

1. Run `bash scripts/setup.sh` to deploy to `~/.claude/commands/`.

## Adding a hook

1. Create `hooks/<name>.py` (Python) or `hooks/<name>.sh` (shell).

   Hook scripts receive tool invocation data as JSON on stdin and must:
   - Exit 0 silently when there is nothing to report
   - Print a JSON object `{"systemMessage": "..."}` when reporting a warning
   - Never block — always exit 0 after reporting

2. Update `global/settings.json` to register the hook under the appropriate event (`PreToolUse`, `PostToolUse`).

3. Run `bash scripts/setup.sh` to deploy the script to `~/.claude/hooks/` and merge the configuration into `~/.claude/settings.json`.

Hook input format (JSON on stdin):

```json
{
  "tool_name": "Bash",
  "tool_input": {
    "command": "git commit -m 'feat: example'"
  }
}
```

## CI and releases

| When | What runs |
|------|-----------|
| Push to any branch | Tests on Linux and macOS, shellcheck, markdown lint |
| Pull request to `main` | The same on the merged result, plus CodeQL, dependency review, and the title check |
| Merge to `main` | Tests and CodeQL. `main` accepts only a linear history with the required checks passing. |
| Tag `vX.Y.Z` | Tests, package, install from the package, attestation, GitHub release |
| Weekly | CodeQL, and Dependabot updates for GitHub Actions |

Branch names follow the commit types: `feat/...`, `fix/...`, `docs/...`, `ci/...`.

### Publish a release

1. In a pull request, rename `[Unreleased]` in `CHANGELOG.md` to the new version and add an empty `[Unreleased]` above it.
2. After the merge, tag `main`:

```bash
git checkout main && git pull
git tag -a v0.6.0 -m "v0.6.0" && git push origin v0.6.0
```

The release fails if the changelog has no section for that version. Published tags cannot be moved or deleted.

### Verify a release

```bash
gh attestation verify claude-code-lean-config-0.6.0.tar.gz --repo DaniSick/claude-code-lean-config
```

This confirms that the archive was built by this repository's workflow.

## Conventions

- **Commit messages**: conventional commits (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`)
- **Agents and skills**: goals, constraints, and what to report, not step-by-step procedures
- **Frontmatter**: quote any value that contains `:`, which is invalid YAML otherwise
- **`global/CLAUDE.md`**: before adding a line, confirm that Claude gets it wrong without it
- **Hooks**: always non-blocking (exit 0, warning only); graceful failure on any exception
- **Settings reference**: `global/settings.json` contains only what this system manages — no personal preferences
- **No false claims**: do not document a feature as available if it has not been confirmed

## Repository structure

```
global/             source for ~/.claude/ root files
agents/             source for ~/.claude/agents/
hooks/              source for ~/.claude/hooks/
templates/          project CLAUDE.md template
.claude/commands/   source for ~/.claude/commands/ (and local skills)
.claude/settings.json  project-level permissions for this repo
scripts/
  setup.sh          idempotent installer
  test.sh           regression tests
  package.sh        release archive, checksum, and notes
docs/               user-facing documentation
CHANGELOG.md        version history
```
