from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_dependency_freshness as freshness

ROOT = Path(__file__).resolve().parents[2]


def test_freshness_config_points_to_existing_manifests() -> None:
    manifests, include_actions = freshness.load_config(ROOT)
    assert include_actions is True
    assert "pypi" in manifests
    assert all(path.is_file() for paths in manifests.values() for path in paths)


def test_deferrals_file_is_valid_json_object() -> None:
    path = ROOT / ".github" / "dependency-deferrals.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    assert isinstance(data.get("deferrals"), dict)


def test_declared_pypi_and_workflow_actions_have_numeric_floors() -> None:
    manifests, _ = freshness.load_config(ROOT)
    pypi_packages = freshness.load_pypi(ROOT, manifests["pypi"])
    action_packages = freshness.load_workflow_actions(ROOT)
    assert pypi_packages
    assert action_packages
    assert all(pkg["minimum"] for pkg in pypi_packages), pypi_packages
    assert all(pkg["minimum"] for pkg in action_packages), action_packages
