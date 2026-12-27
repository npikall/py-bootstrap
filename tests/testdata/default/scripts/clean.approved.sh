#!/usr/bin/env bash
#
# Remove Build and Cache files and directories

cd "$(dirname -- "$0")/.." || exit

targets=(
	.cache/
	.coverage
	.pytest_cache/
	.ruff_cache/
	.venv/
	build/
	dist/
	init.just
	site/
)
rm -rf -- "${targets[@]}" || exit

find . -name '*.egg' -exec rm -f {} + || exit
find . -name '*.egg-info' -exec rm -rf {} + || exit
find . -name '*.pyc' -exec rm -f {} + || exit
find . -name '*.pyo' -exec rm -f {} + || exit
find . -name '*~' -exec rm -f {} + || exit
find . -name '.DS_Store' -exec rm -rf {} + || exit
find . -name '__pycache__' -exec rm -rf {} +
