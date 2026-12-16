# Contributing

Issues and pull requests are welcome, in English or Spanish. Code and prompts are in English.

Open an issue before adding an agent, a command, or a rule. This project tries to stay small, so a proposal should show a task that Claude gets wrong without it. See the [design principles](docs/architecture.md#design-principles).

## Workflow

```bash
bash scripts/setup.sh            # deploys to ~/.claude/, with backups
bash scripts/test.sh
bash tests/test-hook.sh
bash tests/test-frontmatter.sh
```

To avoid touching your own configuration, use a temporary home:

```bash
export HOME="$(mktemp -d)" && mkdir "$HOME/.claude"
```

## Pull requests

- One concern per pull request, with a [conventional commit](https://www.conventionalcommits.org/) title.
- CI must pass. It also runs on every branch you push, so you can check before opening one.
- The installer must keep the user's own settings and files.
- For a prompt change, include an example of the output before and after.
- Pin GitHub Actions to a commit SHA. Dependabot keeps them current.

Report security issues [privately](SECURITY.md), not in an issue.
