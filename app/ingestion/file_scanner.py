import hashlib
from pathlib import Path
from typing import Iterator

from loguru import logger

from app.core.constants import MAX_FILE_SIZE_MB, DEFAULT_ENCODING
from app.core.exceptions import IngestionError
from app.ingestion.models import CodeFile


EXCLUDED_DIRS = {
    ".git",
    "__pycache__",
    "venv",
    ".venv",         
    "node_modules",
    ".idea",
    ".vscode",
}



def compute_hash(content: str) -> str:
    return hashlib.sha256(content.encode(DEFAULT_ENCODING)).hexdigest()


def scan_codebase(root: Path) -> Iterator[CodeFile]:
    if not root.exists():
        raise IngestionError(f"Path does not exist: {root}")

    for path in root.rglob("*.py"):
        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue

        try:
            size = path.stat().st_size
            if size > MAX_FILE_SIZE_MB * 1024 * 1024:
                logger.warning(f"Skipping large file: {path}")
                continue

            content = path.read_text(encoding=DEFAULT_ENCODING)
            yield CodeFile(
                path=path,
                relative_path=path.relative_to(root),
                content=content,
                content_hash=compute_hash(content),
                size_bytes=size,
            )

        except Exception as e:
            logger.error(f"Failed to ingest file {path}: {e}")
            continue
