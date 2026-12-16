#!/usr/bin/env bash
# package.sh — Build the release archive, its checksum, and the release notes.
#
# Usage: bash scripts/package.sh v0.6.0 [output-dir]
#
# Fails if CHANGELOG.md has no section for the version, so a release cannot be
# published without notes.

set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TAG="${1:?usage: package.sh <tag> [output-dir]}"
OUT="${2:-dist}"
VERSION="${TAG#v}"
NAME="claude-code-lean-config-${VERSION}"

[[ "$TAG" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "invalid tag: ${TAG}" >&2; exit 1; }
mkdir -p "$OUT"

python3 - "${REPO_DIR}/CHANGELOG.md" "$VERSION" "$TAG" > "${OUT}/notes.md" <<'PY'
import re, sys
path, version, tag = sys.argv[1:]
text = open(path, encoding="utf-8").read()
m = re.search(rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## \[|\Z)", text, re.M | re.S)
if not m or not m.group(1).strip():
    sys.exit(f"CHANGELOG.md has no notes for {version}")
# Relative links do not resolve on the release page.
base = f"https://github.com/DaniSick/claude-code-lean-config/blob/{tag}/"
print(re.sub(r"\]\((?!https?:|#)", f"]({base}", m.group(1).strip()))
PY

git -C "$REPO_DIR" archive --format=tar.gz --prefix="${NAME}/" HEAD > "${OUT}/${NAME}.tar.gz"
cd "$OUT"
if command -v sha256sum >/dev/null; then
    sha256sum "${NAME}.tar.gz" > SHA256SUMS
else
    shasum -a 256 "${NAME}.tar.gz" > SHA256SUMS
fi
echo "packaged ${NAME}.tar.gz"
