#!/usr/bin/env bash
#
# Update the hook and template dependencies, then commit.

cd "$(dirname -- "$0")/.." || exit

if ! git diff --quiet || ! git diff --cached --quiet; then
	echo 'error: commit your changes first' >&2
	exit 1
fi

uvx prek update || exit
uv run scripts/update_template_dependencies.py || exit
git add . || exit

# nothing staged means nothing to commit
git diff --cached --quiet ||
	git commit -m 'chore(template): update template dependencies'
