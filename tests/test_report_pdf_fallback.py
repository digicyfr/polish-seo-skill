"""google_report.py --format all without Pango: HTML and XLSX still written, clear message.

On a Mac without Homebrew's Pango, WeasyPrint fails to dlopen libgobject at
import time. The PDF is skipped; the other formats must still be written and
the message must name the fix (`brew install pango`).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

_SCRIPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts")
if _SCRIPTS not in sys.path:
    sys.path.insert(0, _SCRIPTS)

import google_report  # noqa: E402

DLOPEN_ERROR = OSError("cannot load library 'libgobject-2.0-0': dlopen(libgobject-2.0-0, 0x0002): tried: "
                       "'libgobject-2.0-0' (no such file)")
DATA = {"summary": {"health_score": 71, "business_type": "Agency"}}


@pytest.fixture
def no_pango():
    pytest.importorskip("openpyxl")
    with patch.object(google_report, "HTML", None), \
         patch.object(google_report, "_PDF_IMPORT_ERROR", DLOPEN_ERROR), \
         patch.object(google_report.sys, "platform", "darwin"):
        yield


def test_format_all_writes_html_and_xlsx_when_pdf_libraries_are_missing(tmp_path: Path, no_pango) -> None:
    result = google_report.generate_report("full", DATA, "example.pl", tmp_path, output_format="all")
    suffixes = sorted(Path(f).suffix for f in result["files"])
    assert suffixes == [".html", ".xlsx"]
    assert all(Path(f).is_file() for f in result["files"])
    assert not list(tmp_path.glob("*.pdf"))
    assert "brew install pango" in result["error"]
    assert "Pango" in result["error"] and "libgobject" in result["error"]


def test_cli_reports_a_warning_not_a_failure(tmp_path: Path, no_pango, monkeypatch, capsys) -> None:
    data = tmp_path / "audit.json"
    data.write_text(google_report.json.dumps(DATA), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["google_report.py", "--type", "full", "--data", str(data),
                                      "--domain", "example.pl", "-o", str(tmp_path), "--format", "all"])
    google_report.main()  # no SystemExit: some formats were written
    out = capsys.readouterr()
    assert out.err.startswith("Warning: ")
    assert "brew install pango" in out.err
    assert "other requested formats were written" in out.err
    assert out.out.count("Generated: ") == 2
