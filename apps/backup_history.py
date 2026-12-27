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

    # ==========================================
    # USER INTERFACE
    # ==========================================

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

        self.backup_table.verticalHeader().setVisible(False)

        layout.addWidget(self.backup_table, 1)

        buttons = QHBoxLayout()

        self.refresh_button = QPushButton("Refresh")
        self.refresh_button.clicked.connect(self.refresh_backups)

        self.open_folder_button = QPushButton("Open Backup Folder")
        self.open_folder_button.clicked.connect(
            self.open_backup_folder
        )

        self.verify_button = QPushButton("Verify Selected")
        self.verify_button.clicked.connect(
            self.verify_selected_backup
        )

        self.delete_button = QPushButton("Delete Selected")
        self.delete_button.setObjectName(
            "backupHistoryDeleteButton"
        )
        self.delete_button.clicked.connect(
            self.delete_selected_backup
        )

        buttons.addWidget(self.refresh_button)
        buttons.addWidget(self.open_folder_button)
        buttons.addWidget(self.verify_button)
        buttons.addStretch()
        buttons.addWidget(self.delete_button)

        layout.addLayout(buttons)

        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("backupHistoryStatus")
        layout.addWidget(self.status_label)

    # ==========================================
    # UTILITIES
    # ==========================================

    @staticmethod
    def format_size(size):
        size = float(size)

        for unit in ("B", "KB", "MB", "GB", "TB"):
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

        return f"{size:.2f} PB"

    def get_backup_files(self):
        if not self.backup_directory.exists():
            return []

        try:
            return sorted(
                self.backup_directory.glob("*.zip"),
                key=lambda path: path.stat().st_mtime,
                reverse=True
            )
        except OSError:
            return []

    def get_backup_contents(self, backup):
        try:
            with ZipFile(backup, "r") as archive:
                return str(len(archive.infolist()))

        except (BadZipFile, OSError):
            return "Invalid ZIP"

    # ==========================================
    # BACKUP HISTORY
    # ==========================================

    def refresh_backups(self):
        self.backup_table.setRowCount(0)

        try:
            self.backup_directory.mkdir(
                parents=True,
                exist_ok=True
            )
        except OSError as error:
            self.summary_label.setText(
                "Unable to access backup directory."
            )
            self.status_label.setText(str(error))
            return

        backups = self.get_backup_files()

        total_size = 0
        valid_count = 0

        for backup in backups:
            try:
                stat = backup.stat()

                if not backup.is_file():
                    continue

                total_size += stat.st_size

                created = datetime.fromtimestamp(
                    stat.st_mtime
                ).strftime("%Y-%m-%d %I:%M %p")

                contents = self.get_backup_contents(backup)

                if contents != "Invalid ZIP":
                    valid_count += 1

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
                        item.setToolTip(str(backup))

                    elif column == 1:
                        item.setData(
                            Qt.ItemDataRole.UserRole,
                            stat.st_size
                        )

                    self.backup_table.setItem(
                        row, column, item
                    )

            except OSError:
                continue

        count = self.backup_table.rowCount()

        self.summary_label.setText(
            f"{count} backup file(s) | "
            f"{valid_count} readable ZIP archive(s) | "
            f"Total storage: {self.format_size(total_size)}"
        )

        self.status_label.setText(
            "Backup list updated"
        )

    # ==========================================
    # SELECTED BACKUP
    # ==========================================

    def selected_backup_path(self):
        row = self.backup_table.currentRow()

        if row < 0:
            return None

        item = self.backup_table.item(row, 0)

        if item is None:
            return None

        path = item.data(Qt.ItemDataRole.UserRole)

        if not path:
            return None

        return Path(path)

    def validate_backup_path(self, backup):
        try:
            resolved_directory = self.backup_directory.resolve()
            resolved_backup = backup.resolve()

            return (
                resolved_backup.parent == resolved_directory
                and resolved_backup.suffix.lower() == ".zip"
                and resolved_backup.is_file()
            )

        except OSError:
            return False

    # ==========================================
    # OPEN BACKUP FOLDER
    # ==========================================

    def open_backup_folder(self):
        try:
            self.backup_directory.mkdir(
                parents=True,
                exist_ok=True
            )

            os.startfile(str(self.backup_directory))

        except (OSError, AttributeError) as error:
            QMessageBox.warning(
                self,
                "Unable to Open Folder",
                str(error)
            )

    # ==========================================
    # VERIFY BACKUP
    # ==========================================

    def verify_selected_backup(self):
        backup = self.selected_backup_path()

        if backup is None:
            QMessageBox.information(
                self,
                "No Backup Selected",
                "Select a backup before verifying."
            )
            return

        if not self.validate_backup_path(backup):
            QMessageBox.warning(
                self,
                "Invalid Backup",
                "The selected backup is missing or outside "
                "the Novux backup directory."
            )
            self.refresh_backups()
            return

        try:
            with ZipFile(backup, "r") as archive:
                damaged_file = archive.testzip()

            if damaged_file is None:
                QMessageBox.information(
                    self,
                    "Backup Verification",
                    f"{backup.name}\n\n"
                    "The ZIP archive passed its integrity check."
                )

                self.status_label.setText(
                    f"Verified: {backup.name}"
                )

            else:
                QMessageBox.warning(
                    self,
                    "Backup Verification Failed",
                    f"The archive contains a damaged file:\n"
                    f"{damaged_file}"
                )

                self.status_label.setText(
                    "Backup integrity check failed."
                )

        except (BadZipFile, OSError) as error:
            QMessageBox.warning(
                self,
                "Backup Verification Failed",
                str(error)
            )

            self.status_label.setText(
                "Unable to verify the selected backup."
            )

    # ==========================================
    # DELETE BACKUP
    # ==========================================

    def delete_selected_backup(self):
        backup = self.selected_backup_path()

        if backup is None:
            QMessageBox.information(
                self,
                "No Backup Selected",
                "Select a backup before deleting."
            )
            return

        if not self.validate_backup_path(backup):
            QMessageBox.warning(
                self,
                "Invalid Backup",
                "The selected file is outside the backup "
                "directory or no longer exists."
            )

            self.refresh_backups()
            return

        answer = QMessageBox.question(
            self,
            "Delete Backup",
            f"Are you sure you want to delete:\n\n"
            f"{backup.name}?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            if not self.validate_backup_path(backup):
                raise OSError(
                    "The backup file is no longer available."
                )

            backup.unlink()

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

            self.status_label.setText(
                "Backup deletion failed."
            )
