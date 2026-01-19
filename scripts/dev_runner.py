from pathlib import Path
from app.ingestion.file_scanner import scan_codebase
from app.core.logging import setup_logging

logger = setup_logging()

def main():
    root = Path(".")
    for code_file in scan_codebase(root):
        logger.info(f"Ingested: {code_file.relative_path}")

if __name__ == "__main__":
    main()
