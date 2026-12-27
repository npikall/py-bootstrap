#!/usr/bin/env bash
#
# Review received files from the Approval Test and approve or deny them

for tool in delta gum; do
	if ! command -v "$tool" >/dev/null; then
		echo "error: '$tool' is not installed" >&2
		exit 1
	fi
done

# fd 3 keeps stdin free for gum.
while IFS= read -r -d '' received <&3; do
	approved=${received%.received*}.approved${received##*.received}
	old=$approved
	[[ -f $old ]] || old=/dev/null
	delta --paging=never "$old" "$received" # exits 1 on differences
	if gum confirm --default=false "Approve $received?"; then
		mv -- "$received" "$approved" || exit
	fi
done 3< <(find . -name '*.received*' -print0)
