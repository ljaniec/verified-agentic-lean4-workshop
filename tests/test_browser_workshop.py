import os
import subprocess
from pathlib import Path

import pytest

from scripts.browser_workshop import check_unfinished_starter

ROOT = Path(__file__).resolve().parents[1]


def check_file(candidate: Path, *options: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [str(ROOT / "workshop"), "browser", "check", *options, candidate.name],
        cwd=candidate.parent,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


@pytest.mark.parametrize(
    ("source", "accepted"),
    [
        ("example : 1 = 1 := by rfl\n", True),
        ("example : 1 = 2 := by rfl\n", False),
    ],
)
def test_candidate_check_uses_real_lean_from_another_directory(
    tmp_path: Path, source: str, accepted: bool
) -> None:
    candidate = tmp_path / "Candidate.lean"
    candidate.write_text(source)
    result = check_file(candidate)
    assert (result.returncode == 0) == accepted
    assert ("BROWSER_FILE_OK" in result.stdout) == accepted
    if accepted:
        assert "no task comparison" in result.stdout
        assert "BROWSER_TASK_OK" not in result.stdout
    else:
        assert "rfl" in result.stdout
        assert "Candidate rejected by Lean" in result.stderr


def test_missing_candidate_cannot_report_success(tmp_path: Path) -> None:
    result = check_file(tmp_path / "Absent.lean")
    assert result.returncode != 0
    assert "BROWSER_FILE_OK" not in result.stdout


def test_expected_failure_cannot_mask_another_error(tmp_path: Path) -> None:
    starter = tmp_path / "Broken.lean"
    starter.write_text("example : 1 = 2 := by rfl\nexample : True := by skip\n")
    with pytest.raises(RuntimeError, match="Unexpected starter result"):
        check_unfinished_starter(starter, "unsolved goals")


def test_task_check_requires_original_model_and_claim(tmp_path: Path) -> None:
    candidate = tmp_path / "Current.lean"
    starter = ROOT / "course/browser/starters/05_AgentRepair.lean"
    source = starter.read_text(encoding="utf-8")
    candidate.write_text(source)
    rejected = check_file(candidate, "--task", "05")
    assert rejected.returncode != 0
    assert "rfl" in rejected.stdout
    assert "BROWSER_TASK_OK" not in rejected.stdout

    repaired = source.replace("  rfl -- Intentionally wrong:", "  decide -- Repaired:")
    candidate.write_text(repaired)
    accepted = check_file(candidate, "--task", "05")
    assert accepted.returncode == 0, accepted.stderr
    assert "BROWSER_TASK_OK 05" in accepted.stdout

    for changed in (
        repaired.replace("Safe (step activeState .deactivate)", "True"),
        repaired.replace("⟨.active, true, true, true⟩", "⟨.active, true, true, false⟩"),
        "example : True := by trivial\n",
    ):
        candidate.write_text(changed)
        assert check_file(candidate).returncode == 0
        result = check_file(candidate, "--task", "05")
        assert result.returncode != 0
        assert "does not match the starter" in result.stderr
        assert "BROWSER_TASK_OK" not in result.stdout


def test_unpinned_lean_cannot_report_success(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    lean = tmp_path / "lean"
    lean.write_text("#!/bin/sh\necho 0.0.0\n")
    lean.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    candidate = tmp_path / "Current.lean"
    candidate.write_text("example : True := by trivial\n")
    result = check_file(candidate)
    assert result.returncode != 0
    assert "Found Lean 0.0.0" in result.stderr
    assert "BROWSER_FILE_OK" not in result.stdout


def test_unknown_task_is_an_error() -> None:
    result = subprocess.run(
        [str(ROOT / "workshop"), "browser", "show", "99"],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert result.returncode != 0
    assert "invalid choice" in result.stderr
