#!/usr/bin/env bash
#
# Draft a new Release.

cd "$(dirname -- "$0")/.." || exit

target=${1:?usage: release.sh <major|minor|patch|...|semver>}

ensure_clean() {
	git diff --quiet && git diff --cached --quiet
}

check_dependencies() {
	uvx prek update --check &&
		uv run scripts/update_template_dependencies.py --check
}

set_version() {
	case $target in
		[0-9]*.[0-9]*.[0-9]*) uv version "$target" || return ;;
		*) uv version --bump "$target" || return ;;
	esac
	uv lock
}

commit_and_tag() {
	local version=$1
	git add pyproject.toml uv.lock CHANGELOG.md || return
	git commit -m "chore(release): bump version to $version" || return
	git tag -a "v$version"
}

die() {
	echo "error: $1" >&2
	exit 1
}

ensure_clean || die 'commit your changes first'
check_dependencies || die "dependency check failed, run 'just update' first"
set_version || exit
version=$(uv version --short) || exit
just changelog --tag "$version" || exit
commit_and_tag "$version" || exit

printf '\033[32m%s\033[0m\n' "Release complete. Run 'git push && git push --tags'."
