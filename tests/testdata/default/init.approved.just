# DELETE THIS FILE IF GIT IS ALREADY INITIALIZED

# initialize a git repo and setup venv
init: venv
    git init
    @just hooks-install
    git add .
    - just hooks
    @just _remove_init
    just --fmt --unstable
    git add .
    git commit -m "initial commit"
    @echo "{{ GREEN }}{{ BOLD }}Git has been initialized{{ NORMAL }}"


_remove_init:
    find . -name 'init.just' -exec rm -f {} +
    - sed '7,8d' justfile > justfile.tmp && mv justfile.tmp justfile


