from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_divergence as divergence
import check_links
import check_upstream_updates as checker

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"


def test_maintained_documents_exist_and_their_links_resolve() -> None:
    problems = [
        f"{path}: {problem}"
        for path in check_links.iter_documents()
        for problem in check_links.check_document(path)
    ]
    assert problems == []


def test_both_readmes_link_each_other_and_name_the_upstream() -> None:
    zh = (ROOT / "README.md").read_text(encoding="utf-8")
    en = (ROOT / "README.en.md").read_text(encoding="utf-8")
    assert "README.en.md" in zh and "README.md" in en
    assert "kevintsai1202/immersive-web-skills" in zh
    assert "kevintsai1202/immersive-web-skills" in en
    assert "SanHsien" in zh and "SanHsien" in en


def test_upstream_baseline_is_complete() -> None:
    baseline = checker.load_baseline()
    assert baseline["repo"] == "https://github.com/kevintsai1202/immersive-web-skills.git"
    assert baseline["branch"] == "main"
    assert re.fullmatch(r"[0-9a-f]{40}", baseline["reviewed_through"])
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", baseline["reviewed_date"])
    assert isinstance(baseline["reviewed_pr_through"], int)
    assert isinstance(baseline["reviewed_issue_through"], int)
    assert (ROOT / baseline["decision_log"]).is_file()


def test_upstream_check_is_scheduled_and_strict() -> None:
    workflow = (WORKFLOWS / "upstream-check.yml").read_text(encoding="utf-8")
    assert "cron:" in workflow and "--strict" in workflow


def test_workflows_run_on_windows_with_pinned_actions() -> None:
    for path in WORKFLOWS.glob("*.yml"):
        text = path.read_text(encoding="utf-8")
        assert set(re.findall(r"runs-on: (\S+)", text)) == {"windows-latest"}, path.name
        for action in re.findall(r"uses: (\S+)", text):
            assert re.search(r"@[0-9a-f]{40}$", action), f"{path.name}: {action}"


def test_roadmap_follows_fleet_format() -> None:
    text = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
    for heading in (
        "## 現況",
        "## 近期：可以直接動手",
        "## 中期：等條件成立再做",
        "## 刻意不做",
        "## 維護方式",
    ):
        assert heading in text, heading


def test_divergence_comparison_catches_unregistered_and_stale_entries() -> None:
    unregistered, stale = divergence.compare(
        {"README.md", ".gitignore"},
        {"README.md", "obsolete.md"},
    )
    assert unregistered == {".gitignore"}
    assert stale == {"obsolete.md"}


def test_divergence_registry_matches_repository_history() -> None:
    baseline = divergence.load_baseline()
    base_sha = baseline["reviewed_through"]
    if not divergence.base_commit_available(base_sha, ROOT):
        return
    owned = divergence.owned_files_at_base(base_sha, ROOT)
    pairs = divergence.changed_since_base(base_sha, ROOT)
    doc_text = (ROOT / "docs" / "DIVERGENCE.md").read_text(encoding="utf-8")
    actual = divergence.compute_divergent_files(pairs, owned)
    registered = divergence.parse_registered_paths(doc_text)
    unregistered, stale = divergence.compare(actual, registered)
    assert unregistered == set()
    assert stale == set()
    assert divergence.malformed_rows(doc_text) == []
