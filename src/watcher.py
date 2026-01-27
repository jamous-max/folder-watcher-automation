import time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from config import INPUT_DIR, WATCHED_EXTENSIONS
from processor import process_file


class NewFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        if file_path.suffix.lower() in WATCHED_EXTENSIONS:
            print(f"New file detected: {file_path.name}")
            process_file(file_path)


def process_existing_files():
    for file_path in INPUT_DIR.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in WATCHED_EXTENSIONS:
            print(f"Processing existing file: {file_path.name}")
            process_file(file_path)


def start_watcher():
    # Step 1: process files already present
    process_existing_files()

    # Step 2: start live watcher
    event_handler = NewFileHandler()
    observer = Observer()
    observer.schedule(event_handler, str(INPUT_DIR), recursive=False)
    observer.start()

    print("Watching folder for new files...")
    print("WATCHING PATH =", INPUT_DIR)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
