import os
from pathlib import Path
from datetime import datetime
from zipfile import ZipFile, BadZipFile

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTableWidget, QTableWidgetItem,
    QHeaderView, QMessageBox
)


class BackupHistory(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("backupHistory")
        self.setWindowTitle("Backup History")
        self.setMinimumSize(650, 450)
        self.resize(850, 570)

        self.backup_directory = (
            Path(__file__).resolve().parent.parent / "backups"
        )

        self.setup_ui()
        self.refresh_backups()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 22, 22, 22)
        layout.setSpacing(14)

        title = QLabel("BACKUP HISTORY")
        title.setObjectName("backupHistoryTitle")

        subtitle = QLabel(
            "Review and manage ZIP backups created by Novux"
        )
        subtitle.setObjectName("backupHistorySubtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        self.summary_label = QLabel("No backups found")
        self.summary_label.setObjectName("backupHistorySummary")
        layout.addWidget(self.summary_label)

        self.backup_table = QTableWidget(0, 4)
        self.backup_table.setObjectName("backupHistoryTable")
        self.backup_table.setHorizontalHeaderLabels([
            "Backup Name", "Size", "Created", "Contents"
        ])

        self.backup_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.backup_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.backup_table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        self.backup_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        layout.addWidget(self.backup_table, 1)

        buttons = QHBoxLayout()

        self.refresh_button = QPushButton("Refresh")
        self.refresh_button.clicked.connect(self.refresh_backups)

        self.open_folder_button = QPushButton("Open Backup Folder")
        self.open_folder_button.clicked.connect(self.open_backup_folder)

        self.delete_button = QPushButton("Delete Selected")
        self.delete_button.setObjectName("backupHistoryDeleteButton")
        self.delete_button.clicked.connect(self.delete_selected_backup)

        buttons.addWidget(self.refresh_button)
        buttons.addWidget(self.open_folder_button)
        buttons.addStretch()
        buttons.addWidget(self.delete_button)

        layout.addLayout(buttons)

        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("backupHistoryStatus")
        layout.addWidget(self.status_label)

    @staticmethod
    def format_size(size):
        size = float(size)

        for unit in ("B", "KB", "MB", "GB", "TB"):
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024

        return f"{size:.1f} PB"

    def refresh_backups(self):
        self.backup_table.setRowCount(0)

        self.backup_directory.mkdir(
            parents=True, exist_ok=True
        )

        backups = sorted(
            self.backup_directory.glob("*.zip"),
            key=lambda path: path.stat().st_mtime,
            reverse=True
        )

        for backup in backups:
            try:
                stat = backup.stat()
                created = datetime.fromtimestamp(
                    stat.st_mtime
                ).strftime("%Y-%m-%d %I:%M %p")

                contents = "Unknown"

                try:
                    with ZipFile(backup, "r") as archive:
                        contents = str(len(archive.infolist()))
                except (BadZipFile, OSError):
                    contents = "Invalid ZIP"

                row = self.backup_table.rowCount()
                self.backup_table.insertRow(row)

                values = [
                    backup.name,
                    self.format_size(stat.st_size),
                    created,
                    contents,
                ]

                for column, value in enumerate(values):
                    item = QTableWidgetItem(value)

                    if column == 0:
                        item.setData(
                            Qt.ItemDataRole.UserRole,
                            str(backup.resolve())
                        )

                    self.backup_table.setItem(row, column, item)

            except OSError:
                continue

        count = self.backup_table.rowCount()

        self.summary_label.setText(
            f"{count} backup file(s) found"
        )
        self.status_label.setText(
            "Backup list updated"
        )

    def selected_backup_path(self):
        row = self.backup_table.currentRow()

        if row < 0:
            return None

        item = self.backup_table.item(row, 0)

        if item is None:
            return None

        return Path(
            item.data(Qt.ItemDataRole.UserRole)
        )

    def open_backup_folder(self):
        self.backup_directory.mkdir(
            parents=True, exist_ok=True
        )

        try:
            os.startfile(str(self.backup_directory))
        except OSError as error:
            QMessageBox.warning(
                self,
                "Unable to Open Folder",
                str(error)
            )

    def delete_selected_backup(self):
        backup = self.selected_backup_path()

        if backup is None:
            QMessageBox.information(
                self,
                "No Backup Selected",
                "Select a backup before deleting."
            )
            return

        try:
            resolved_backup = backup.resolve()
            resolved_directory = self.backup_directory.resolve()

            if resolved_backup.parent != resolved_directory:
                QMessageBox.warning(
                    self,
                    "Invalid Backup",
                    "The selected file is outside the backup directory."
                )
                return

            if not resolved_backup.is_file():
                QMessageBox.warning(
                    self,
                    "Backup Not Found",
                    "The selected backup no longer exists."
                )
                self.refresh_backups()
                return

            answer = QMessageBox.question(
                self,
                "Delete Backup",
                f"Are you sure you want to delete:\n\n{backup.name}?",
                QMessageBox.StandardButton.Yes
                | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )

            if answer != QMessageBox.StandardButton.Yes:
                return

            resolved_backup.unlink()

            self.status_label.setText(
                f"Deleted {backup.name}"
            )
            self.refresh_backups()

        except OSError as error:
            QMessageBox.warning(
                self,
                "Delete Failed",
                str(error)
            )
