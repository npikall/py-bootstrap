#!/usr/bin/env bash
set -euo pipefail

for tool in delta gum; do
	command -v "$tool" >/dev/null || { echo "error: '$tool' is not installed" >&2; exit 1; }
done

# fd 3 keeps stdin free for gum.
while IFS= read -r -d '' received <&3; do
	approved="${received%.received*}.approved${received##*.received}"
	old="$approved"
	[ -f "$old" ] || old=/dev/null
	delta --paging=never "$old" "$received" || true # exits 1 on differences
	if gum confirm --default=false "Approve $received?"; then
		mv "$received" "$approved"
	fi
done 3< <(find . -name '*.received*' -print0)
