import os
import subprocess
from pathlib import Path

import pytest
from conftest import render_project
from test_approvals import VARIANTS

KNOWN_FAILURES = {"custom_names": "uv_build cannot find the renamed module"}

CONFIGURATIONS = [
    pytest.param(
        overrides,
        id=name,
        marks=[pytest.mark.xfail(reason=KNOWN_FAILURES[name], strict=True)]
        if name in KNOWN_FAILURES
        else [],
    )
    for name, overrides in ({"default": {}} | VARIANTS).items()
]


def run(project: Path, *command: str) -> subprocess.CompletedProcess[str]:
    env = {key: value for key, value in os.environ.items() if key != "VIRTUAL_ENV"}
    return subprocess.run(  # noqa: S603
        command, cwd=project, env=env, capture_output=True, text=True, check=False
    )


@pytest.mark.parametrize("overrides", CONFIGURATIONS)
def test_rendered_project_passes_its_hooks(
    overrides: dict[str, object], tmp_path: Path
):
    project = render_project(overrides, tmp_path)
    run(project, "git", "init", "--quiet").check_returncode()
    run(project, "git", "add", ".").check_returncode()

    hooks = run(project, "uvx", "prek", "run", "--all-files")

    assert hooks.returncode == 0, (
        "`just init` shows hook errors to the user of a new project.\n"
        "Change the source in template/ so that it renders what the hooks expect. "
        "Do not disable the hook.\n\n"
        f"{hooks.stdout}{hooks.stderr}"
    )
