# Changelog

All notable changes to this project are documented here. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.6.0] — 2026-12-16

### Added

- CI runs on every branch, not only `main` and pull requests.
- Pull requests are checked for a conventional title and for vulnerable dependencies.
- Pushing a version tag publishes a release with notes from this file, a checksum, and a signed [build attestation](docs/development.md#verify-a-release).
- Architecture guidance in `global/CLAUDE.md`: for structural decisions that are costly to reverse, Claude shows approaches that differ, how they combine, and how they grow, then recommends one. Nothing is mandatory. Cost: about 193 tokens per session.
- `/architecture` explores those options in depth, for a new or an existing project.

Checked informally with one run per prompt, before and after. On a new project and on an existing one, Claude went from a single design to three combinable options with growth signals, at similar length. A small edit was still answered with only a diff.

## [0.5.0] — 2026-12-16

**Renamed from `claude-engineering-system` to `claude-code-lean-config`.** GitHub redirects the old URL. The `CES_*` variables, the `CES:PERSONAL` markers, and the backup path keep their names, so existing installs keep working.

Follows Anthropic's current guidance on prescriptive harnesses, and this repo's own eval, where the configured system did no better than plain Claude. Always-in-context cost drops from about 5,488 to 794 estimated tokens.

### Changed

- `global/CLAUDE.md` rewritten from 231 lines to about 40. It keeps preferences, authorization limits, and evidence rules. Effort tiers, read limits, agent bans, checklists, and mandatory tables are gone.
- Claude no longer asks for a response mode before starting a task.
- `/mode` keeps its six names, but a mode now affects only the reply, the diff size, or when Claude checks in. It no longer restricts reading, tools, or agents.
- Agents state goals instead of checklists. They can run tests and other commands, which their prompts used to forbid. File editing tools are disabled through `disallowedTools`.
- Commands set `disable-model-invocation: true`: no context cost, and only the user can start them.
- `/sec-audit` defaults to one pass over the whole target instead of one agent per vulnerability class.
- `scripts/measure-tokens.sh` counts agent and command descriptions, which it previously left out.
- `templates/project-CLAUDE.md` asks only for what Claude cannot find in the repo.

### Security

- `secret-scan.py` now checks files staged by the same command (`git add . && git commit`, `git commit -am`), which it used to miss. The warning names the file and no longer prints the secret.
- The base configuration no longer adds permissions. Claude Code already allows read-only commands, and `Bash(git branch*)` and `Bash(git remote*)` also approved destructive forms. Existing installs keep theirs: see [installation](docs/installation.md#from-040-or-earlier).
- GitHub Actions are pinned to commit SHAs and run with read-only tokens. CodeQL and Dependabot added.

### Added

- macOS works without `sha256sum`.
- `scripts/setup.sh` removes retired agents and commands from `~/.claude/`, after a backup. It only touches files in its manifest.

### Removed

- `docs/sec-fixture.py`, replaced by `docs/eval/fixture-blind.py`.
- `@security-auth`, `@security-data`, `@security-deps`, `@security-injection`, `@security-logic`, `@security-web`. Use `@security`.

### Fixed

- Eval runs use a git repository, so the built-in `/security-review` no longer fails in them.
- `docs/eval/RESULTS.md`: corrected one mis-scored run, and documented a fourth run that had been left out.
- `banner.md` and `theme.md` had invalid YAML frontmatter (unquoted `:`).

## [0.4.0] — 2026-11-05

### Added

- **Personal additions block** in `global/CLAUDE.md`: a `<!-- CES:PERSONAL_START/END -->` section
  at the bottom where users set their default mode, stack rules, or any overrides.
  Survived `git pull && bash scripts/setup.sh` — user content is never overwritten.
- `deploy_claude_md()` in `scripts/setup.sh`: extracts the personal block from the existing
  `~/.claude/CLAUDE.md` before overwriting, writes it to a temp file, and re-injects it after
  deploy. Shell-safe: no heredoc interpolation of user content.
- `/mode` persistence tip now explicitly references the personal additions section in
  `~/.claude/CLAUDE.md` for a global default, and the project `CLAUDE.md` for a per-project one.

### Changed

- `~/.claude/commands/` compatibility note updated: confirmed working in Claude Code 2.1.87+ —
  skills deploy globally and appear in every session. The uncertainty warning is removed.
- `templates/project-CLAUDE.md`: replaced bare `TODO` placeholders in code blocks with
  concrete commented-out examples across all major stacks.

## [0.3.1] — 2026-10-23

### Added

- Cross-reference validation in `scripts/test.sh` (section 7): checks that every `@agent`
  and `` `/command` `` reference in `global/CLAUDE.md` and `.claude/commands/` resolves to a
  real file. Self-tests with agent and command fixtures included.
- Risk-based escalation rules in `global/CLAUDE.md`: explicit triggers for `deep` effort
  (auth, sessions, schema migrations, public API contracts, shared utilities), a performance
  trigger for new ORM queries inside loops, and a failure-recovery rule that escalates to
  `/investigate-bug` after two consecutive failures on the same problem.
- Expanded permissions in `global/settings.json`: PHP/Composer/Laravel commands and
  `npm run lint` / `npm run typecheck` added to the allowlist (16 new entries, total 32).

## [0.3.0] — 2026-10-23

### Added

- Three new response modes beyond `ferb`/`explained`/`auto`:
  - **ninja** — maximum compression. Zero prose during work, final response is diff + one-line outcome.
  - **surgical** — one file, one zone, no agents, no exploration. For pinpoint fixes.
  - **blueprint** — 3-5 bullet plan → wait OK → execute in ferb. Avoids multi-file rework.
- Strategic saver rules in `ferb` (now its own section in `global/CLAUDE.md`):
  no announcing before tool calls, no re-reading files already in context,
  `grep`/`find` to locate before opening, one update per task, no decision
  surveys, batched questions at the end, no agents for light/normal tasks,
  no restating prompts or tool output, no filler words.
- `/mode` skill updated to accept all six values and show them in `AskUserQuestion`.
- `docs/token-budget.md` revised with the new permanent footprint
  (~3,030 tokens) and how the saver modes actually produce savings.

### Changed

- `global/CLAUDE.md` grew by ~880 tokens to carry the mode definitions
  and strategic rules. The design bet is that the per-task savings from
  the new rules exceed the per-turn cost.
- README shows the new mode list and the updated token footprint.

## [0.2.0] — 2026-10-23

### Added

- `LICENSE` (MIT) as a real file, matching the README claim.
- `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`.
- `.github/ISSUE_TEMPLATE/` with bug and feature forms.
- `.github/PULL_REQUEST_TEMPLATE.md` with per-component checklist.
- `.github/FUNDING.yml`.
- `scripts/uninstall.sh`: reads the manifest at `~/.claude/backups/ces/manifest.json` and either removes or restores (`--restore`) every managed file. Also strips the permissions and hook entries that `global/settings.json` contributed, leaving user keys intact. Supports `--dry-run` and `--yes`.
- `scripts/doctor.sh`: health check for required tools, repository shape, Claude Code environment, deployment drift, `settings.json` validity, and hook executability. Exits `0`/`1`/`2`; supports `--json`.
- `scripts/measure-tokens.sh`: reports the token cost of every file the system deploys. Uses `tiktoken` when installed, falls back to a bytes/3.5 heuristic. Supports `--json`.
- `.github/workflows/ci.yml`: GitHub Actions pipeline on Ubuntu and macOS — shellcheck, setup, verify, frontmatter check, hook tests, full suite, doctor, uninstall dry-run and apply, markdown lint.
- `.markdownlint.json` with pragmatic defaults.
- `tests/hook-fixtures/`: 3 positive (password, AWS, Bearer) and 2 negative (doc text, env var) diffs.
- `tests/test-hook.sh`: exercises `secret-scan.py` against the fixtures with a mocked `git` on `PATH`.
- `tests/test-frontmatter.sh`: validates YAML frontmatter in every agent and skill (`name:` matches filename, `description:` present and under 500 characters).
- `docs/token-budget.md`: explains the real per-turn token cost and when the system is a net save vs. a net cost.

### Fixed

- `hooks/secret-scan.py`: credential patterns are now anchored to `^\+.*?` instead of `^\+.{0,10}`, so AWS access keys and Bearer tokens are detected regardless of their position in the added line. Adds GitHub PAT prefix detection (`ghp_`, `gho_`, `ghu_`, `ghs_`, `ghr_`).

## [0.1.1] — 2026-10-13

- **Advanced security engineering system** — orchestrator + 6 domain specialists + `/sec-audit` skill:
  - `agents/security.md` (rewritten as orchestrator): scope assessment, specialist selection table, direct analysis for narrow scope, coverage matrix format
  - `agents/security-auth.md`: authentication flows, session management, JWT/OAuth, IDOR/BOLA, mass assignment, multi-tenancy
  - `agents/security-injection.md`: SQL/NoSQL/command injection, XSS (all contexts), SSRF, path traversal, deserialization, dynamic eval
  - `agents/security-web.md`: CSRF, CORS, CSP, security headers, rate limiting, API exposure, GraphQL, WebSocket, caching
  - `agents/security-data.md`: file upload/download, hardcoded secrets, crypto configuration, TLS, sensitive data in logs/exports
  - `agents/security-logic.md`: business logic flaws, state machine violations, race conditions/TOCTOU, resource exhaustion, compound chains
  - `agents/security-deps.md`: package CVEs (with explicit training-cutoff limitation), abandoned packages, lockfile integrity, supply chain
  - `.claude/commands/sec-audit.md`: full audit orchestration — assess → select specialists → parallel execution → compound analysis → report with coverage matrix
  - `docs/sec-fixture.py`: synthetic vulnerable Python file (SQLi, hardcoded secret, missing auth/IDOR, command injection) for verifying analysis quality
- **UI/UX engineering capability**:
  - `.claude/commands/ui-review.md`: structured audit skill (inspect visual system → identify with evidence → implement → validate)
  - `global/CLAUDE.md`: compact UI/UX section (~8 lines) with visual system principles
- **Adaptive effort policy**: three levels (light/normal/deep) in `global/CLAUDE.md`
- **Response modes** (ferb/explained/auto): in `global/CLAUDE.md`; `/mode` skill to switch within session
- `hooks/secret-scan.py`: PreToolUse hook that warns before `git commit` if the staged diff contains credential-like patterns. Non-blocking.
- `global/settings.json`: hooks configuration for `secret-scan.py`.
- `scripts/setup.sh`: hook deployment for `.py` and `.sh` files; additive merge of `hooks` section in `settings.json`.
- `scripts/test.sh`: automated regression tests covering JSON validity, frontmatter, no-secrets scan, hook behavior, and deployment verification.
- `docs/installation.md`: install, update, uninstall, WSL2 notes.
- `docs/usage.md`: agents, skills, hook, project setup.
- `docs/configuration.md`: settings merge strategy, permissions reference, hooks configuration.
- `docs/troubleshooting.md`: common errors and recovery steps.
- `docs/development.md`: contributing, conventions, hook and agent authoring guide.

### Changed

- `global/settings.json`: removed personal preferences (`theme`, `model`, `includeCoAuthoredBy`). The reference file now contains only what this system manages.
- `templates/project-CLAUDE.md`: replaced framework-specific entry point examples with generic equivalents.
- `docs/architecture.md`: updated to reflect hooks deployment, settings management, and installer design.
- `README.md`: rewritten as a concise open-source project README.

### Removed

- `docs/audit-baseline.md`: internal historical document, no user value.
- `docs/agents-inventory.md`: content merged into `docs/usage.md`.
- `hooks/README.md`: design content moved to `docs/development.md`.

---

## [0.1.0] — 2026-10-13

### Added

- `global/CLAUDE.md`: universal engineering principles (detect stack, investigate before modifying, non-negotiable rules, quality checklist, security rules, audit output format, commit discipline).
- `agents/architect.md`, `agents/security.md`, `agents/performance.md`, `agents/reviewer.md`: four read-only specialized agents.
- `global/settings.json`: 16 read-only permissions for safe inspection commands.
- `.claude/commands/audit-module.md`, `investigate-bug.md`, `safe-refactor.md`, `pre-commit-review.md`: four workflow skills.
- `templates/project-CLAUDE.md`: generic project CLAUDE.md template.
- `scripts/setup.sh`: idempotent installer with sha256 checksums, backups, verify mode, and additive settings merge.
