#!/usr/bin/env bash
# Publish the tracked Wiki/ source directory to the separate GitHub Wiki repo.
# Run from the project root after setting WIKI_URL, e.g.
# export WIKI_URL="https://github.com/USERNAME/REPO.wiki.git"
set -euo pipefail

if [[ -z "${WIKI_URL:-}" ]]; then
  echo "Set WIKI_URL to your GitHub Wiki clone URL first."
  exit 1
fi

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

git clone "$WIKI_URL" "$TMP_DIR/wiki"
cp -R Wiki/. "$TMP_DIR/wiki/"

(
  cd "$TMP_DIR/wiki"
  git add .
  if git diff --cached --quiet; then
    echo "Wiki is already up to date."
    exit 0
  fi
  git commit -m "Update project wiki"
  git push
)
