from pathlib import Path
from datetime import datetime
from config import PROCESSED_DIR


def process_file(file_path: Path):
    """Move a processed file to the processed folder with a timestamp."""

    # Create processed folder if it doesn't exist
    PROCESSED_DIR.mkdir(exist_ok=True)

    # Add timestamp to filename to avoid overwriting
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    new_name = f"{file_path.stem}_{timestamp}{file_path.suffix}"

    destination = PROCESSED_DIR / new_name

    # Move file
    file_path.rename(destination)

    # Simple confirmation message
    print(f"Processed and moved: {destination.name}")
