from pathlib import Path

# Base project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Folders
INPUT_DIR = BASE_DIR / "input"
PROCESSED_DIR = BASE_DIR / "processed"
LOG_DIR = BASE_DIR / "logs"

# File extensions to watch
WATCHED_EXTENSIONS = [".txt", ".csv", ".pdf"]
