import os
import tempfile

from pathlib import Path

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView
)


class CleanupScanWorker(QThread):

    scan_finished = Signal(object)
    scan_failed = Signal(str)

    def __init__(self, directory):
        super().__init__()
        self.directory = Path(directory)

    def run(self):

        files_found = []

        try:
            for root, directories, files in os.walk(
                self.directory,
                followlinks=False
            ):

                directories[:] = [
                    folder
                    for folder in directories
                    if not (Path(root) / folder).is_symlink()
                ]

                for filename in files:

                    path = Path(root) / filename

                    try:
                        if path.is_symlink() or not path.is_file():
                            continue

                        size = path.stat().st_size

                        files_found.append({
                            "path": str(path),
                            "size": size
                        })

                    except OSError:
                        continue

            files_found.sort(
                key=lambda item: item["size"],
                reverse=True
            )

            self.scan_finished.emit(files_found)

        except Exception as error:
            self.scan_failed.emit(str(error))


class SystemCleanup(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("systemCleanup")

        self.files_found = []
        self.scan_worker = None

        self.setup_ui()
        self.scan_temporary_files()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(14)

        title = QLabel("System Cleanup")
        title.setObjectName("appTitle")

        subtitle = QLabel(
            "Review temporary files before removing them."
        )
        subtitle.setObjectName("appDescription")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        self.total_label = QLabel("0 B FOUND")
        self.total_label.setObjectName("cleanupTotal")

        layout.addWidget(self.total_label)

        buttons = QHBoxLayout()

        self.scan_button = QPushButton(
            "Scan Temporary Files"
        )
        self.scan_button.clicked.connect(
            self.scan_temporary_files
        )

        self.delete_button = QPushButton(
            "Delete Selected Files"
        )
        self.delete_button.clicked.connect(
            self.delete_selected_files
        )

        buttons.addWidget(self.scan_button)
        buttons.addWidget(self.delete_button)

        layout.addLayout(buttons)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels([
            "File",
            "Size",
            "Location"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QTableWidget.SelectionMode.ExtendedSelection
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setAlternatingRowColors(True)

        layout.addWidget(self.table, 1)

        self.status_label = QLabel("READY")
        self.status_label.setObjectName("appStatus")

        layout.addWidget(self.status_label)

    @staticmethod
    def format_size(size):

        units = ["B", "KB", "MB", "GB", "TB"]

        size = float(max(0, size))

        for unit in units:
            if size < 1024:
                return f"{size:.2f} {unit}"

            size /= 1024

        return f"{size:.2f} PB"

    def scan_temporary_files(self):

        if self.scan_worker and self.scan_worker.isRunning():
            return

        self.files_found = []
        self.table.setRowCount(0)

        self.total_label.setText("SCANNING...")
        self.status_label.setText(
            "SCANNING TEMPORARY FILES..."
        )

        self.scan_button.setEnabled(False)
        self.delete_button.setEnabled(False)

        temporary_directory = Path(tempfile.gettempdir())

        self.scan_worker = CleanupScanWorker(
            temporary_directory
        )

        self.scan_worker.scan_finished.connect(
            self.handle_scan_finished
        )

        self.scan_worker.scan_failed.connect(
            self.handle_scan_failed
        )

        self.scan_worker.start()

    def handle_scan_finished(self, files_found):

        self.files_found = files_found

        total_size = sum(
            item["size"]
            for item in files_found
        )

        self.table.setUpdatesEnabled(False)

        try:
            self.table.setRowCount(len(files_found))

            for row, item in enumerate(files_found):

                path = Path(item["path"])

                values = [
                    path.name,
                    self.format_size(item["size"]),
                    str(path.parent)
                ]

                for column, value in enumerate(values):

                    table_item = QTableWidgetItem(str(value))

                    if column == 0:
                        table_item.setData(
                            Qt.ItemDataRole.UserRole,
                            str(path)
                        )

                    self.table.setItem(
                        row,
                        column,
                        table_item
                    )

        finally:
            self.table.setUpdatesEnabled(True)

        self.total_label.setText(
            f"{self.format_size(total_size)} FOUND"
        )

        self.status_label.setText(
            f"SCAN COMPLETE  /  {len(files_found)} FILES"
        )

        self.scan_button.setEnabled(True)
        self.delete_button.setEnabled(True)

    def handle_scan_failed(self, message):

        self.scan_button.setEnabled(True)
        self.delete_button.setEnabled(True)

        self.total_label.setText("SCAN FAILED")
        self.status_label.setText(
            f"SCAN ERROR  /  {message}"
        )

    def delete_selected_files(self):

        selected_rows = sorted({
            index.row()
            for index in self.table.selectionModel().selectedRows()
        })

        if not selected_rows:
            QMessageBox.information(
                self,
                "No Selection",
                "Select the temporary files you want to delete."
            )
            return

        confirmation = QMessageBox.question(
            self,
            "Confirm Cleanup",
            f"Delete {len(selected_rows)} selected temporary files?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        deleted = 0
        failed = 0

        temporary_directory = Path(tempfile.gettempdir()).resolve()

        for row in selected_rows:

            item = self.table.item(row, 0)

            if item is None:
                failed += 1
                continue

            raw_path = item.data(
                Qt.ItemDataRole.UserRole
            )

            if not raw_path:
                failed += 1
                continue

            path = Path(raw_path)

            try:
                resolved_parent = path.parent.resolve()

                if not resolved_parent.is_relative_to(
                    temporary_directory
                ):
                    failed += 1
                    continue

                if path.is_symlink() or not path.is_file():
                    failed += 1
                    continue

                path.unlink()
                deleted += 1

            except OSError:
                failed += 1

        QMessageBox.information(
            self,
            "Cleanup Finished",
            f"Deleted: {deleted}\n"
            f"Could not delete: {failed}"
        )

        self.scan_temporary_files()

    def closeEvent(self, event):

        if self.scan_worker and self.scan_worker.isRunning():
            self.scan_worker.wait()

        super().closeEvent(event)
