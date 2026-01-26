import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from config import INPUT_DIR, WATCHED_EXTENSIONS
from processor import process_file


class NewFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        file_path = INPUT_DIR / event.src_path.split(INPUT_DIR.as_posix() + "/")[-1]

        if file_path.suffix.lower() in WATCHED_EXTENSIONS:
            print(f"New file detected: {file_path.name}")
            process_file(file_path)


def start_watcher():
    event_handler = NewFileHandler()
    observer = Observer()
    observer.schedule(event_handler, str(INPUT_DIR), recursive=False)
    observer.start()

    print(f"Watching folder: {INPUT_DIR}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
S