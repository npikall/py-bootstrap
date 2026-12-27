#!/usr/bin/env bash
#
# Render the template into `rendered` folder.

cd "$(dirname -- "$0")/.." || exit

workflows='[
"Lint_Format",
"Documentation",
"Publish_PyPI",
"Release_GitHub",
"Test_Coverage",
"Test_Platforms"
]'

copier copy . ./rendered --overwrite --trust --defaults -r HEAD \
	--data project_name=example \
	--data author_fullname='John Doe' \
	--data author_email=john.doe@mail.com \
	--data author_username=jdoe \
	--data ci_github=true \
	--data "ci_github_workflows=$workflows" \
	--data ci_gitlab=true \
	--data editor='["editorconfig","vscode"]' \
	--data repo_name=example \
	--data include_docs=true \
	--data changelog_tool=git-cliff \
	--data copyright_license=MIT
