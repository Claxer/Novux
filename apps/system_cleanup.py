import os
import tempfile
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView
)


class SystemCleanup(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("systemCleanup")
        self.files_found = []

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

        self.total_label = QLabel("0 MB FOUND")
        self.total_label.setObjectName("cleanupTotal")

        layout.addWidget(self.total_label)

        buttons = QHBoxLayout()

        scan_button = QPushButton("Scan Temporary Files")
        scan_button.clicked.connect(self.scan_temporary_files)

        delete_button = QPushButton("Delete Selected Files")
        delete_button.clicked.connect(self.delete_selected_files)

        buttons.addWidget(scan_button)
        buttons.addWidget(delete_button)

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

        layout.addWidget(self.table, 1)

        self.status_label = QLabel("READY")
        self.status_label.setObjectName("appStatus")
        layout.addWidget(self.status_label)

    def format_size(self, size):

        units = ["B", "KB", "MB", "GB"]

        for unit in units:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

        return f"{size:.2f} TB"

    def scan_temporary_files(self):

        self.files_found = []
        self.table.setRowCount(0)

        temporary_directory = Path(tempfile.gettempdir())
        total_size = 0

        try:
            for root, directories, files in os.walk(
                temporary_directory
            ):

                directories[:] = [
                    folder for folder in directories
                    if not (Path(root) / folder).is_symlink()
                ]

                for filename in files:

                    path = Path(root) / filename

                    try:
                        if path.is_symlink() or not path.is_file():
                            continue

                        size = path.stat().st_size

                        self.files_found.append({
                            "path": path,
                            "size": size
                        })

                        total_size += size

                    except (OSError, PermissionError):
                        continue

        except (OSError, PermissionError) as error:
            self.status_label.setText(
                f"SCAN ERROR  /  {error}"
            )
            return

        self.files_found.sort(
            key=lambda item: item["size"],
            reverse=True
        )

        for item in self.files_found:

            row = self.table.rowCount()
            self.table.insertRow(row)

            path = item["path"]

            values = [
                path.name,
                self.format_size(item["size"]),
                str(path.parent)
            ]

            for column, value in enumerate(values):
                self.table.setItem(
                    row,
                    column,
                    QTableWidgetItem(str(value))
                )

        self.total_label.setText(
            f"{self.format_size(total_size)} FOUND"
        )

        self.status_label.setText(
            f"SCAN COMPLETE  /  {len(self.files_found)} FILES"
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
            | QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        deleted = 0
        failed = 0

        for row in selected_rows:

            if row >= len(self.files_found):
                continue

            path = self.files_found[row]["path"]

            try:
                if path.is_file() and not path.is_symlink():
                    path.unlink()
                    deleted += 1

            except OSError:
                failed += 1

        QMessageBox.information(
            self,
            "Cleanup Finished",
            f"Deleted: {deleted}\nCould not delete: {failed}"
        )

        self.scan_temporary_files()
