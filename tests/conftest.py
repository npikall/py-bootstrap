import contextlib
import io
from pathlib import Path
from typing import Final

import pytest
from approvaltests.approvals import set_default_reporter
from approvaltests.reporters.report_quietly import ReportQuietly
from copier import run_copy

DEFAULT_ANSWERS: Final = {
    "project_name": "example",
    "author_fullname": "John Doe",
    "author_email": "john.doe@mail.com",
    "author_username": "jdoe",
    "ci_github": True,
    "ci_github_workflows": (
        ' ["Lint_Format",'
        ' "Documentation",'
        ' "Publish_PyPI",'
        ' "Release_GitHub",'
        ' "Test_Coverage",'
        ' "Test_Platforms"]'
    ),
    "ci_gitlab": True,
    "repo_name": "example",
    "include_docs": True,
    "changelog_tool": "git-cliff",
    "copyright_license": "MIT",
    "py_dist_name": "example",
    "py_import_name": "example",
    "editor": ' ["editorconfig", "vscode"]',
}


# Approved files keep the names of the rendered files, such as test_meta.approved.py.
collect_ignore = ["testdata"]

# `just review` shows the diffs, so a failing test must not open a diff tool.
set_default_reporter(ReportQuietly())


def render_project(overrides: dict[str, object], path: Path) -> Path:
    cwd = Path(__file__).resolve().parent.parent
    with contextlib.redirect_stdout(io.StringIO()):
        run_copy(
            src_path=str(cwd),
            dst_path=path,
            unsafe=True,
            data=DEFAULT_ANSWERS | overrides,
            vcs_ref="HEAD",
        )
    return path


@pytest.fixture(scope="module")
def copied_project(tmp_path_factory: pytest.TempPathFactory) -> Path:
    return render_project({}, tmp_path_factory.mktemp("default"))
