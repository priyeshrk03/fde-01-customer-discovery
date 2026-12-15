import shutil
from pathlib import Path

import pytest

from tools.validate_discovery import main, parse_metrics, parse_requirements, validate

REPO_ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def repo_copy(tmp_path: Path) -> Path:
    dst = tmp_path / "repo"
    shutil.copytree(REPO_ROOT / "docs", dst / "docs")
    shutil.copy(REPO_ROOT / "README.md", dst / "README.md")
    return dst


def _edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"fixture text not found: {old!r}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_real_package_is_consistent():
    report = validate(REPO_ROOT)
    assert report.ok, report.errors
    assert len(report.notes) == 4
    assert len(report.requirements) >= 10
    assert len(report.metrics) >= 5


def test_cli_exit_codes(repo_copy: Path, capsys):
    assert main([str(repo_copy)]) == 0
    (repo_copy / "docs/workflows.md").unlink()
    assert main([str(repo_copy)]) == 1
    assert "Missing required file: docs/workflows.md" in capsys.readouterr().out


def test_missing_file_detected(repo_copy: Path):
    (repo_copy / "docs/client-brief.md").unlink()
    errors = validate(repo_copy).errors
    assert "Missing required file: docs/client-brief.md" in errors


def test_unreferenced_requirement_detected(repo_copy: Path):
    _edit(
        repo_copy / "docs/requirements.md",
        "| FR-13 |",
        "| FR-99 | A brand new orphan requirement | Could | IN-01 | P-01 |\n| FR-13 |",
    )
    errors = validate(repo_copy).errors
    assert "FR-99: not referenced by any other document" in errors


def test_dangling_reference_detected(repo_copy: Path):
    with (repo_copy / "docs/workflows.md").open("a", encoding="utf-8") as fh:
        fh.write("\nSee also FR-77.\n")
    errors = validate(repo_copy).errors
    assert "docs/workflows.md: references unknown requirement FR-77" in errors


def test_metric_without_definition_detected(repo_copy: Path):
    _edit(repo_copy / "docs/success-metrics.md", "- **Definition:** Share of raised", "- Share of raised")
    errors = validate(repo_copy).errors
    assert "M-06: missing definition" in errors


def test_metric_baseline_must_be_to_be_measured(repo_copy: Path):
    _edit(
        repo_copy / "docs/success-metrics.md",
        "- **Baseline:** To be measured from acquirer portal history",
        "- **Baseline:** 93%",
    )
    errors = validate(repo_copy).errors
    assert "M-05: baseline must be marked 'To be measured'" in errors


def test_interview_note_must_be_illustrative(repo_copy: Path):
    note = repo_copy / "docs/interview-notes/IN-03-finance.md"
    note.write_text(note.read_text(encoding="utf-8").replace("ILLUSTRATIVE", "Draft"), encoding="utf-8")
    errors = validate(repo_copy).errors
    assert "IN-03-finance.md: must be marked ILLUSTRATIVE" in errors


def test_trace_to_unknown_note_detected(repo_copy: Path):
    note = repo_copy / "docs/interview-notes/IN-04-support-lead.md"
    note.unlink()
    errors = validate(repo_copy).errors
    assert "FR-03: traces to unknown interview note IN-04" in errors


def test_parse_requirements_flags_bad_priority_and_duplicates():
    text = (
        "| FR-01 | Do a thing | Must | IN-01 | P-01 |\n"
        "| FR-01 | Again | Must | IN-01 | P-01 |\n"
        "| FR-02 | Other | Maybe | IN-02 | P-02 |\n"
        "| FR-03 | No trace | Should | none | P-03 |\n"
    )
    reqs, errors = parse_requirements(text)
    assert set(reqs) == {"FR-01", "FR-02", "FR-03"}
    assert "Duplicate requirement ID FR-01" in errors
    assert any(e.startswith("FR-02: priority 'Maybe'") for e in errors)
    assert "FR-03: no source interview note (IN-xx) for traceability" in errors


def test_parse_metrics_requires_target_and_requirement_link():
    text = (
        "### M-01: Something\n"
        "- **Definition:** a definition\n"
        "- **Baseline:** To be measured\n"
        "- **Requirements:** FR-50\n"
    )
    ids, errors = parse_metrics(text, {"FR-01"})
    assert ids == ["M-01"]
    assert "M-01: missing proposed target" in errors
    assert "M-01: links unknown requirement FR-50" in errors
