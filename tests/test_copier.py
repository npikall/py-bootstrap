import re
from pathlib import Path


def test_init_just_deletes_correct_content_in_justfile(copied_project: Path):
    init_just = (copied_project / "init.just").read_text()
    lines = (copied_project / "justfile").read_text().splitlines()
    start, end = re.findall(r"sed '(\d+),(\d+)d'", init_just)[0]

    assert lines[int(start) : int(end)] == ['import? "init.just"']
