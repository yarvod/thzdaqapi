#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  ./release.sh <version>

Example:
  ./release.sh 0.2.0
  ./release.sh v0.2.0

What the script does:
  1) Validates git working tree is clean
  2) Updates [project].version in pyproject.toml
  3) Runs ruff + pytest
  4) Creates release commit and annotated tag
  5) Pushes branch + tag
  6) GitHub Actions (on tag push) publishes to PyPI and creates GitHub Release
EOF
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi

if [[ $# -ne 1 ]]; then
  usage
  exit 1
fi

RAW_VERSION="$1"
VERSION="${RAW_VERSION#v}"
TAG="v${VERSION}"

if [[ ! "${VERSION}" =~ ^[0-9]+\.[0-9]+\.[0-9]+([.-][0-9A-Za-z]+)*$ ]]; then
  echo "Invalid version: ${RAW_VERSION}" >&2
  echo "Expected semantic version like 0.2.0 or 1.0.0-rc1" >&2
  exit 1
fi

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "This script must be run inside a git repository" >&2
  exit 1
fi

if ! git diff --quiet || ! git diff --cached --quiet; then
  echo "Working tree is not clean. Commit/stash changes first." >&2
  exit 1
fi

if git rev-parse -q --verify "refs/tags/${TAG}" >/dev/null; then
  echo "Tag already exists: ${TAG}" >&2
  exit 1
fi

if [[ -x ".venv/bin/python" ]]; then
  PYTHON_BIN=".venv/bin/python"
elif command -v python3 >/dev/null 2>&1; then
  PYTHON_BIN="python3"
else
  echo "Python is required (.venv/bin/python or python3)" >&2
  exit 1
fi

if ! command -v uv >/dev/null 2>&1; then
  echo "uv is required but not found in PATH" >&2
  exit 1
fi

CURRENT_BRANCH="$(git branch --show-current)"
if [[ -z "${CURRENT_BRANCH}" ]]; then
  echo "Unable to detect current git branch" >&2
  exit 1
fi

echo "Updating pyproject.toml to version ${VERSION}"
"${PYTHON_BIN}" - "${VERSION}" <<'PY'
from pathlib import Path
import sys

target_version = sys.argv[1]
path = Path("pyproject.toml")
lines = path.read_text(encoding="utf-8").splitlines(keepends=True)

in_project = False
updated = False

for idx, line in enumerate(lines):
    stripped = line.strip()
    if stripped == "[project]":
        in_project = True
        continue
    if in_project and stripped.startswith("[") and stripped != "[project]":
        break
    if in_project and stripped.startswith("version = "):
        lines[idx] = f'version = "{target_version}"\n'
        updated = True
        break

if not updated:
    raise SystemExit("Could not find [project].version in pyproject.toml")

path.write_text("".join(lines), encoding="utf-8")
PY

echo "Running checks"
uv run ruff check src tests
uv run pytest -q

echo "Creating release commit and tag ${TAG}"
git add pyproject.toml
if git diff --cached --quiet; then
  echo "Version in pyproject.toml already ${VERSION}; skipping release commit"
else
  git commit -m "chore(release): ${TAG}"
fi
git tag -a "${TAG}" -m "Release ${TAG}"

echo "Pushing branch ${CURRENT_BRANCH} and tag ${TAG}"
git push origin "${CURRENT_BRANCH}"
git push origin "${TAG}"

echo "Tag ${TAG} pushed. GitHub Actions pipeline started."
