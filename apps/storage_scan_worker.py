import os
import heapq

from PySide6.QtCore import QThread, Signal


class StorageScanWorker(QThread):

    progress_changed = Signal(str)
    scan_finished = Signal(object)
    scan_failed = Signal(str)

    MAX_LARGEST_FILES = 15
    PROGRESS_INTERVAL = 500

    def __init__(self, folder_path):
        super().__init__()
        self.folder_path = os.path.abspath(folder_path)

    def run(self):
        try:
            total_size = 0
            total_files = 0
            total_folders = 0

            largest_files = []
            folder_sizes = {}

            self.progress_changed.emit("Starting folder scan...")

            def handle_walk_error(error):
                # Skip folders that cannot be accessed.
                pass

            for current_path, directories, files in os.walk(
                self.folder_path,
                topdown=True,
                followlinks=False,
                onerror=handle_walk_error
            ):

                if self.isInterruptionRequested():
                    return

                # Ignore hidden/system-style folders beginning with $.
                directories[:] = [
                    folder for folder in directories
                    if not folder.startswith("$")
                    and not os.path.islink(
                        os.path.join(current_path, folder)
                    )
                ]

                total_folders += len(directories)

                for filename in files:

                    if self.isInterruptionRequested():
                        return

                    file_path = os.path.join(current_path, filename)

                    try:
                        if os.path.islink(file_path):
                            continue

                        file_size = os.path.getsize(file_path)

                    except OSError:
                        continue

                    total_size += file_size
                    total_files += 1

                    relative_path = os.path.relpath(
                        current_path,
                        self.folder_path
                    )

                    if relative_path == ".":
                        folder_name = "Selected folder"
                    else:
                        folder_name = relative_path.split(os.sep)[0]

                    folder_sizes[folder_name] = (
                        folder_sizes.get(folder_name, 0) + file_size
                    )

                    file_info = {
                        "name": filename,
                        "path": file_path,
                        "size": file_size
                    }

                    # Keep only the 15 largest files instead of
                    # storing and repeatedly sorting every file.
                    entry = (
                        file_size,
                        total_files,
                        file_info
                    )

                    if len(largest_files) < self.MAX_LARGEST_FILES:
                        heapq.heappush(largest_files, entry)

                    elif file_size > largest_files[0][0]:
                        heapq.heapreplace(largest_files, entry)

                    if total_files % self.PROGRESS_INTERVAL == 0:
                        self.progress_changed.emit(
                            f"Scanned {total_files:,} files..."
                        )

            if self.isInterruptionRequested():
                return

            largest_files_result = [
                item[2] for item in sorted(
                    largest_files,
                    key=lambda item: item[0],
                    reverse=True
                )
            ]

            result = {
                "folder_path": self.folder_path,
                "total_size": total_size,
                "total_files": total_files,
                "total_folders": total_folders,
                "largest_files": largest_files_result,
                "folder_sizes": sorted(
                    folder_sizes.items(),
                    key=lambda item: item[1],
                    reverse=True
                )
            }

            self.progress_changed.emit(
                f"Scan complete: {total_files:,} files found."
            )

            self.scan_finished.emit(result)

        except Exception as error:
            self.scan_failed.emit(str(error))
