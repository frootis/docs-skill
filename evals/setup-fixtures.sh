#!/usr/bin/env bash
# Materializes the fixture trees in evals/fixtures/ into runnable git repos.
# Each fixture is a series of commit-N/ directories; commits are replayed in
# order, with each commit-N/MESSAGE file used as the commit message.
#
# Usage: ./setup-fixtures.sh [target-dir]    (default: evals/run)
set -euo pipefail
cd "$(dirname "$0")"

target="${1:-run}"
mkdir -p "$target"

for fixture in fixtures/*/; do
  name="$(basename "$fixture")"
  repo="$target/$name"
  rm -rf "$repo"
  mkdir -p "$repo"
  git -C "$repo" init -q -b main
  git -C "$repo" config user.name "Eval Fixture"
  git -C "$repo" config user.email "fixture@example.com"
  for commit in "$fixture"commit-*/; do
    rsync -a --exclude MESSAGE "$commit" "$repo/"
    git -C "$repo" add -A
    git -C "$repo" commit -qm "$(cat "$commit/MESSAGE")"
  done
  echo "built $repo ($(git -C "$repo" rev-list --count HEAD) commits)"
done
