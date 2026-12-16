#!/usr/bin/env python3
"""PreToolUse hook: warn when a git commit may include credential-like content.

Input:  JSON from stdin (Claude Code hook protocol)
Output: JSON systemMessage naming the file and kind of match, never the value
Effect: Non-blocking. It never prevents the commit, and exits 0 on any error.

The hook runs before the command. When the same command also stages files
(`git add . && git commit`, `git commit -am`), the index does not hold them
yet, so the working tree is scanned as well.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PATTERNS = [
    ("credential assignment", re.compile(
        r'(?:password|passwd|secret|api[_-]?key|private[_-]?key|access[_-]?token|auth[_-]?token)'
        r'\s*[=:]\s*["\']?[^\s"\']{8,}', re.IGNORECASE)),
    ("bearer token", re.compile(r'Bearer\s+[A-Za-z0-9+/=_\-]{20,}', re.IGNORECASE)),
    ("AWS access key", re.compile(r'(?:AKIA|ASIA)[A-Z0-9]{16}')),
    ("GitHub token", re.compile(r'(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}')),
    ("private key block", re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')),
]

COMMIT = re.compile(r'\bgit\b[^&|;\n]*\bcommit\b')
COMMIT_ALL = re.compile(r'\bcommit\b[^&|;\n]*\s(?:-[a-z]*a[a-z]*|--all)\b')
ADD = re.compile(r'\bgit\b[^&|;\n]*\badd\b')

MAX_HITS = 5
MAX_UNTRACKED_FILES = 200
MAX_FILE_BYTES = 512 * 1024


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args], capture_output=True, text=True, errors="replace", timeout=2
    )
    return result.stdout


def added_lines(diff: str):
    """Yield (file, text) for each line a diff adds."""
    name = "staged changes"
    for line in diff.splitlines():
        if line.startswith("+++ "):
            name = line[4:].removeprefix("b/")
        elif line.startswith("+"):
            yield name, line[1:]


def untracked_lines():
    root = git("rev-parse", "--show-toplevel").strip()
    names = git("-C", root, "ls-files", "--others", "--exclude-standard", "-z").split("\0")
    for name in [n for n in names if n][:MAX_UNTRACKED_FILES]:
        path = Path(root, name)
        if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_FILE_BYTES:
            continue
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            yield name, line


def candidates(command: str):
    yield from added_lines(git("diff", "--cached"))
    adds = bool(ADD.search(command))
    if adds or COMMIT_ALL.search(command):
        yield from added_lines(git("diff"))
    if adds:
        yield from untracked_lines()


def main() -> None:
    data = json.load(sys.stdin)
    if data.get("tool_name") != "Bash":
        return
    command = data.get("tool_input", {}).get("command", "")
    if not COMMIT.search(command):
        return

    hits = []
    for name, text in candidates(command):
        for kind, pattern in PATTERNS:
            if pattern.search(text) and (name, kind) not in hits:
                hits.append((name, kind))
        if len(hits) >= MAX_HITS:
            break

    if hits:
        found = "\n".join(f"  {name}: {kind}" for name, kind in hits)
        print(json.dumps({"systemMessage": (
            "WARNING: this commit may include credentials.\n"
            f"{found}\n"
            "The commit was not blocked. If a match is real, remove it from the commit "
            "and rotate the credential."
        )}))


if __name__ == "__main__":
    try:
        main()
    except Exception:  # A broken scan must never get in the way of the commit.
        pass
