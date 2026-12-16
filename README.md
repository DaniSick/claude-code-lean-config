# Lean Claude Code Config

[![CI](https://github.com/DaniSick/claude-code-lean-config/actions/workflows/ci.yml/badge.svg)](https://github.com/DaniSick/claude-code-lean-config/actions/workflows/ci.yml)
[![CodeQL](https://github.com/DaniSick/claude-code-lean-config/actions/workflows/codeql.yml/badge.svg)](https://github.com/DaniSick/claude-code-lean-config/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A small, versioned configuration for [Claude Code](https://code.claude.com/docs) that adds about 1000 tokens to a session. It states preferences and limits, and leaves the method to the model.

It began as a much larger system with eleven agents, mandatory checklists, and response modes. I tested that version against Claude with no configuration and it did not find more bugs, so I removed most of it. The [results](docs/eval/RESULTS.md) are in the repo.

## What you get

| Component | What it does | In context |
|-----------|--------------|------------|
| [`CLAUDE.md`](global/CLAUDE.md) | When to ask, when to show design options, how to report evidence, git conventions | Every session, ~800 tokens |
| [Five agents](agents) | Security, review, performance, architecture, and test quality, each with a separate context and no file editing tools | Descriptions only, ~200 tokens |
| [Ten commands](.claude/commands) | Workflows such as `/architecture` and `/investigate-bug` | Nothing until you type one |
| [Credential hook](hooks/secret-scan.py) | Warns when a `git commit` may include a secret | Nothing |
| [Status line](docs/statusline.md) | Model, branch, and context use, with themes | Nothing |

Token figures are estimates from `scripts/measure-tokens.sh`.

## Install

Requires `git`, `bash`, and `python3` 3.9 or later, on Linux, macOS, or WSL2. Tested with Claude Code 2.1.350.

```bash
git clone https://github.com/DaniSick/claude-code-lean-config.git
cd claude-code-lean-config
bash scripts/setup.sh
```

This **replaces `~/.claude/CLAUDE.md`** after backing it up to `~/.claude/backups/ces/`. Your other settings are kept. To choose a theme and the permissions for your stack, run `bash scripts/setup.sh --init`, which needs bash 4 or later.

Update with `git pull && bash scripts/setup.sh`. Remove it with `bash scripts/uninstall.sh`, or add `--dry-run` to preview. More in [installation](docs/installation.md).

## Use

```text
@security review the password reset flow
@reviewer check the staged diff
/investigate-bug orders are charged twice when the webhook retries
/safe-refactor src/billing to remove the duplicated tax rules
```

Claude Code already ships `/code-review`, `/security-review`, plan mode, and `/effort`. Use those when they cover the need. The full list is in [usage](docs/usage.md).

### Options, not a fixed architecture

When a decision would be costly to reverse, Claude shows two or three approaches that really differ, how they combine, what to build now, and what would signal that it is time to grow. It recommends one, and you can pick, mix, or bring your own. Small changes are not affected.

```text
/architecture booking app for several clinics
/architecture notifications: email now, SMS and webhooks later
```

No pattern is required or ruled out, and in an existing project the options start from the code you have.

## Does it help?

What the evals of the **earlier, larger version** showed:

- On a single-file fixture, plain Claude and the configured version both found 6 of 6 planted vulnerabilities, with no false positives.
- On a multi-file fixture, both found the individual flaws. One plain run in three connected two of them into an account takeover, and none of the configured runs did.
- The configuration did make reports more uniform.

The samples are small. The current lean version **has not been evaluated**, so its case rests on costing less and on [Anthropic's guidance](docs/architecture.md#design-principles), not on a measured improvement.

## Security

The hook and installer run on your machine, so read them first: [`hooks/`](hooks) and [`scripts/setup.sh`](scripts/setup.sh). Neither uses the network. The hook only warns, so keep [push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection) enabled as well. Report vulnerabilities [privately](SECURITY.md).

## Documentation

- [Installation](docs/installation.md), [usage](docs/usage.md), [configuration](docs/configuration.md), [status line](docs/statusline.md), [troubleshooting](docs/troubleshooting.md)
- [Architecture and design principles](docs/architecture.md), [token budget](docs/token-budget.md), [eval results](docs/eval/RESULTS.md)
- [Contributing](CONTRIBUTING.md), [development](docs/development.md), [changelog](CHANGELOG.md)

## License

[MIT](LICENSE). This is a personal project and is not affiliated with Anthropic.
