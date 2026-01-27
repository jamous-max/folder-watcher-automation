from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = BASE_DIR / "input"
PROCESSED_DIR = BASE_DIR / "processed"
LOG_DIR = BASE_DIR / "logs"

WATCHED_EXTENSIONS = [".txt", ".csv", ".pdf"]

# Ensure folders exist at import time
INPUT_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)
