"""The skills this fork ships stay discoverable, intact, and under Antigravity's size cap."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
# Antigravity loads only this many bytes of a skill's body and drops the rest without an error.
MAX_BODY_BYTES = 24_000


def split_frontmatter(text: str) -> tuple[str, str]:
    match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", text, re.DOTALL)
    assert match, "SKILL.md must start with YAML frontmatter"
    return match.group(1), match.group(2)


def test_every_skill_directory_has_a_skill_file() -> None:
    directories = {path.name for path in (ROOT / "skills").iterdir() if path.is_dir()}
    assert directories == {path.parent.name for path in SKILLS}
    assert directories


@pytest.mark.parametrize("path", SKILLS, ids=lambda path: path.parent.name)
def test_skill_can_be_discovered_and_is_not_truncated(path: Path) -> None:
    frontmatter, body = split_frontmatter(path.read_text(encoding="utf-8"))
    assert re.search(rf"^name: {re.escape(path.parent.name)}$", frontmatter, re.MULTILINE)
    assert re.search(r"^description: *\S", frontmatter, re.MULTILINE)
    assert len(body.encode("utf-8")) < MAX_BODY_BYTES


@pytest.mark.parametrize("path", SKILLS, ids=lambda path: path.parent.name)
def test_skill_references_resolve_and_have_no_orphans(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    link_targets = re.findall(r"\]\((?!https?:|#|mailto:)([^)#\s]+)", text)
    backtick_refs = re.findall(r"`(references/[^`\s]+\.md)`", text)
    referenced = {target for target in (*link_targets, *backtick_refs) if "<" not in target}

    missing = [target for target in sorted(referenced) if not (path.parent / target).is_file()]
    assert missing == [], f"Missing referenced files: {missing}"

    refs_dir = path.parent / "references"
    if refs_dir.is_dir():
        on_disk = {f"references/{item.name}" for item in refs_dir.glob("*.md")}
        orphans = sorted(on_disk - referenced)
        assert orphans == [], f"Unreferenced files in references/: {orphans}"
