set windows-shell := ["powershell"]
set default-list

alias c := clean
alias d := docs
alias l := lint
alias t := test

# run the linter and typechecker [arg:<full|concise|...>]
lint arg="concise":
    uv run ruff check --output-format={{ arg }}
    uv run ty check --output-format={{ arg }}

# run the formatter
fmt:
    uv run ruff check --fix
    uv run ruff format

# run the tests
test *args:
    uv run pytest tests/ {{ args }}

# review the approval tests
review:
    ./scripts/approval.sh

# clean all build/compilation and cache files and directories
clean:
    ./scripts/clean.sh

# install dependencies in local venv
venv:
    uv sync --all-groups --all-extras

# serve the documentation on localhost
docs: venv
    uv run zensical serve

# render template to a temp dir for manual inspection
render:
    ./scripts/render.sh

# write the changelog from commit messages (https://git-cliff.org/)
changelog *args:
    uvx git-cliff -o {{ args }}

# update the hook and template dependencies, then commit
update:
    ./scripts/update.sh

# make a new release [target:<major|minor|patch|...> or semver]
release target: lint test
    ./scripts/release.sh "{{ target }}"
