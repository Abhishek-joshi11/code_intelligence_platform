from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CodeFile:
    path: Path
    relative_path: Path
    content: str
    content_hash: str
    size_bytes: int
