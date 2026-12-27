#!/usr/bin/env bash
#
# Update the pre-commit hooks, then commit.

cd "$(dirname -- "$0")/.." || exit

if ! git diff --quiet || ! git diff --cached --quiet; then
	echo 'error: commit your changes first' >&2
	exit 1
fi

uvx prek update || exit
git add .pre-commit-config.yaml || exit

# nothing staged means nothing to commit
git diff --cached --quiet ||
	git commit -m 'chore: update pre-commit hooks'
