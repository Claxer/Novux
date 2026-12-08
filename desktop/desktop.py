import os

from PySide6.QtCore import QThread, Signal


class StorageScanWorker(QThread):

    progress_changed = Signal(str)
    scan_finished = Signal(object)
    scan_failed = Signal(str)

    def __init__(self, folder_path):
        super().__init__()
        self.folder_path = folder_path

    def run(self):
        try:
            total_size = 0
            total_files = 0
            total_folders = 0

            largest_files = []
            folder_sizes = {}

            self.progress_changed.emit("Starting folder scan...")

            for current_path, directories, files in os.walk(
                self.folder_path,
                topdown=True,
                followlinks=False
            ):

                directories[:] = [
                    folder for folder in directories
                    if not folder.startswith("$")
                ]

                total_folders += len(directories)

                for filename in files:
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

                    largest_files.append({
                        "name": filename,
                        "path": file_path,
                        "size": file_size
                    })

                    if len(largest_files) > 30:
                        largest_files.sort(
                            key=lambda item: item["size"],
                            reverse=True
                        )
                        largest_files = largest_files[:15]

                if total_files and total_files % 500 == 0:
                    self.progress_changed.emit(
                        f"Scanned {total_files:,} files..."
                    )

            largest_files.sort(
                key=lambda item: item["size"],
                reverse=True
            )

            result = {
                "folder_path": self.folder_path,
                "total_size": total_size,
                "total_files": total_files,
                "total_folders": total_folders,
                "largest_files": largest_files[:15],
                "folder_sizes": sorted(
                    folder_sizes.items(),
                    key=lambda item: item[1],
                    reverse=True
                )
            }

            self.scan_finished.emit(result)

        except Exception as error:
            self.scan_failed.emit(str(error))
