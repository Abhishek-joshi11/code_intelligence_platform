from pathlib import Path
from app.ingestion.file_scanner import scan_codebase


def test_scan_codebase(tmp_path: Path):
    file = tmp_path / "test.py"
    file.write_text("print('hello')")

    results = list(scan_codebase(tmp_path))

    assert len(results) == 1
    assert results[0].content == "print('hello')"
