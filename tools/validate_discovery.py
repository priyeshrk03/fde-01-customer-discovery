#!/usr/bin/env python3
"""Consistency checks for the customer-discovery package.

Checks (standard library only):
  * required documents exist
  * 3-4 interview notes exist and each is marked ILLUSTRATIVE
  * requirement IDs are unique, have a MoSCoW priority and trace to existing notes
  * every requirement is referenced outside requirements.md, and no doc references
    an unknown requirement ID
  * every metric has a definition, a "to be measured" baseline, a proposed target and
    links to known requirements

Usage: python tools/validate_discovery.py [repo_root]
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

REQUIRED_FILES = [
    "README.md",
    "docs/problem-statement.md",
    "docs/stakeholder-interview-guide.md",
    "docs/requirements.md",
    "docs/workflows.md",
    "docs/success-metrics.md",
    "docs/client-brief.md",
]
NOTES_DIR = "docs/interview-notes"
MOSCOW = {"Must", "Should", "Could", "Won't"}

REQ_ID = r"(?:FR|NFR)-\d{2}"
REQ_ROW = re.compile(rf"^\|\s*({REQ_ID})\s*\|(.*)$", re.MULTILINE)
REQ_REF = re.compile(rf"\b({REQ_ID})\b")
NOTE_REF = re.compile(r"\b(IN-\d{2})\b")
METRIC_HEADING = re.compile(r"^###\s+(M-\d{2})\b[^\n]*$", re.MULTILINE)


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    requirements: dict[str, dict] = field(default_factory=dict)
    metrics: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_requirements(text: str) -> tuple[dict[str, dict], list[str]]:
    """Return {req_id: {priority, notes}} and a list of parse errors."""
    reqs: dict[str, dict] = {}
    errors: list[str] = []
    for match in REQ_ROW.finditer(text):
        req_id = match.group(1)
        cells = [c.strip() for c in match.group(2).strip().strip("|").split("|")]
        if req_id in reqs:
            errors.append(f"Duplicate requirement ID {req_id}")
            continue
        if len(cells) < 3:
            errors.append(f"{req_id}: expected columns Requirement | Priority | Source notes")
            continue
        description, priority, sources = cells[0], cells[1], cells[2]
        if not description:
            errors.append(f"{req_id}: empty description")
        if priority not in MOSCOW:
            errors.append(f"{req_id}: priority '{priority}' is not one of {sorted(MOSCOW)}")
        notes = NOTE_REF.findall(sources)
        if not notes:
            errors.append(f"{req_id}: no source interview note (IN-xx) for traceability")
        reqs[req_id] = {"priority": priority, "notes": notes}
    if not reqs:
        errors.append("docs/requirements.md: no requirement rows found")
    return reqs, errors


def parse_metrics(text: str, known_reqs: set[str]) -> tuple[list[str], list[str]]:
    """Return metric IDs and errors for metrics missing mandatory parts."""
    errors: list[str] = []
    headings = list(METRIC_HEADING.finditer(text))
    ids: list[str] = []
    for i, h in enumerate(headings):
        metric_id = h.group(1)
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        body = text[h.end() : end]
        if metric_id in ids:
            errors.append(f"Duplicate metric ID {metric_id}")
        ids.append(metric_id)
        definition = re.search(r"\*\*Definition:\*\*\s*(\S.*)", body)
        baseline = re.search(r"\*\*Baseline:\*\*\s*(.*)", body)
        target = re.search(r"\*\*Proposed target:\*\*\s*(\S.*)", body)
        req_line = re.search(r"\*\*Requirements:\*\*\s*(.*)", body)
        if not definition:
            errors.append(f"{metric_id}: missing definition")
        if not baseline or "to be measured" not in baseline.group(1).lower():
            errors.append(f"{metric_id}: baseline must be marked 'To be measured'")
        if not target:
            errors.append(f"{metric_id}: missing proposed target")
        if not req_line or not REQ_REF.findall(req_line.group(1)):
            errors.append(f"{metric_id}: not linked to any requirement")
        else:
            for ref in REQ_REF.findall(req_line.group(1)):
                if ref not in known_reqs:
                    errors.append(f"{metric_id}: links unknown requirement {ref}")
    if not ids:
        errors.append("docs/success-metrics.md: no metrics found (expected '### M-xx: ...')")
    return ids, errors


def validate(root: Path) -> Report:
    report = Report()
    root = Path(root)

    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            report.errors.append(f"Missing required file: {rel}")

    notes_dir = root / NOTES_DIR
    note_files = sorted(notes_dir.glob("IN-*.md")) if notes_dir.is_dir() else []
    if not 3 <= len(note_files) <= 4:
        report.errors.append(f"Expected 3-4 interview notes in {NOTES_DIR}, found {len(note_files)}")
    for nf in note_files:
        m = NOTE_REF.match(nf.name)
        if not m:
            report.errors.append(f"Interview note {nf.name} does not start with an IN-xx id")
            continue
        report.notes.append(m.group(1))
        if "ILLUSTRATIVE" not in _read(nf):
            report.errors.append(f"{nf.name}: must be marked ILLUSTRATIVE")

    req_path = root / "docs/requirements.md"
    if req_path.is_file():
        reqs, errs = parse_requirements(_read(req_path))
        report.requirements = reqs
        report.errors.extend(errs)
        for req_id, info in reqs.items():
            for note in info["notes"]:
                if note not in report.notes:
                    report.errors.append(f"{req_id}: traces to unknown interview note {note}")

    known = set(report.requirements)

    # Every requirement must be referenced at least once outside requirements.md,
    # and other docs must not reference unknown requirement IDs.
    referenced: set[str] = set()
    for doc in sorted((root / "docs").glob("*.md")) if (root / "docs").is_dir() else []:
        if doc.name == "requirements.md":
            continue
        for ref in REQ_REF.findall(_read(doc)):
            referenced.add(ref)
            if known and ref not in known:
                report.errors.append(f"docs/{doc.name}: references unknown requirement {ref}")
    for req_id in sorted(known - referenced):
        report.errors.append(f"{req_id}: not referenced by any other document")

    metrics_path = root / "docs/success-metrics.md"
    if metrics_path.is_file():
        ids, errs = parse_metrics(_read(metrics_path), known)
        report.metrics = ids
        report.errors.extend(errs)

    # de-duplicate while keeping order
    report.errors = list(dict.fromkeys(report.errors))
    return report


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    root = Path(argv[0]) if argv else Path(__file__).resolve().parent.parent
    report = validate(root)
    print(
        f"Interview notes: {len(report.notes)} | requirements: {len(report.requirements)} | "
        f"metrics: {len(report.metrics)}"
    )
    if report.ok:
        print("OK: discovery package is internally consistent")
        return 0
    print(f"FAILED: {len(report.errors)} problem(s)")
    for err in report.errors:
        print(f"  - {err}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
