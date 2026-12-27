from pathlib import Path

import pytest
from approvaltests import Options, verify
from approvaltests.approval_exception import ApprovalException
from approvaltests.namer.templated_custom_namer import TemplatedCustomNamer
from approvaltests.scrubbers import combine_scrubbers, create_regex_scrubber
from conftest import render_project

# Values that change without a change to the template.
SCRUBBER = combine_scrubbers(
    create_regex_scrubber(r"(?<=Copyright )(\(c\) |&copy; )?\d{4}", "<year>"),
    create_regex_scrubber(r"(?<=_commit: ).+", "<commit>"),
    create_regex_scrubber(r"(?<=_src_path: ).+", "<src_path>"),
)

TESTDATA = Path(__file__).resolve().parent / "testdata"

VARIANTS: dict[str, dict[str, object]] = {
    "no_ci_github": {"ci_github": False},
    "single_ci_github_workflow": {"ci_github_workflows": ' ["Test_Coverage"]'},
    "no_ci_gitlab": {"ci_gitlab": False},
    "no_docs": {"include_docs": False},
    "git_changelog": {"changelog_tool": "git-changelog"},
    "license_apache": {"copyright_license": "Apache-2.0"},
    "license_unlicense": {"copyright_license": "Unlicense"},
    "license_none": {"copyright_license": "None"},
    "no_editor": {"editor": "[]"},
    "custom_names": {
        "project_name": "my-awesome-project",
        "repo_name": "awesome-repo",
        "py_dist_name": "my-custom-package",
        "py_import_name": "my_custom_module",
    },
}


def read_project(root: Path) -> dict[str, str]:
    return {
        path.relative_to(root).as_posix(): path.read_text(encoding="utf-8")
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def verify_files(configuration: str, files: dict[str, str]) -> None:
    """Verify every file, so that one run creates all received files."""
    failures = []
    for name, content in files.items():
        path = TESTDATA / configuration / name
        namer = TemplatedCustomNamer(
            f"{path.parent / path.stem}.{{approved_or_received}}{path.suffix}"
        )
        try:
            verify(content, options=Options().with_namer(namer).with_scrubber(SCRUBBER))
        except ApprovalException as error:
            failures.append(str(error))
    assert not failures, "\n".join(failures)


def test_default_project(copied_project: Path):
    files = read_project(copied_project)
    file_list = "".join(f"{name}\n" for name in files)

    verify_files("default", {"_files.txt": file_list, **files})


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_differs_from_default(
    variant: str, copied_project: Path, tmp_path: Path
):
    default = read_project(copied_project)
    got = read_project(render_project(VARIANTS[variant], tmp_path))

    # The answers file repeats the input of the variant, so it is not approved.
    changed = {
        name: content
        for name, content in got.items()
        if name != ".copier-answers.yml" and default.get(name) != content
    }
    file_list = "".join(
        [
            "--- removed ---\n",
            *(f"{name}\n" for name in default if name not in got),
            "--- added or changed ---\n",
            *(f"{name}\n" for name in changed),
        ]
    )

    verify_files(variant, {"_files.txt": file_list, **changed})
