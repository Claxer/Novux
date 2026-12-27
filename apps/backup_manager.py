import os
import zipfile

from pathlib import Path
from datetime import datetime

from PySide6.QtCore import QThread, Signal, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFileDialog, QLineEdit,
    QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView, QProgressBar
)


class BackupWorker(QThread):

    progress_changed = Signal(int)
    backup_finished = Signal(str)
    backup_failed = Signal(str)

    def __init__(
        self,
        source,
        destination,
        excluded_directory=None
    ):
        super().__init__()

        self.source = Path(source).resolve()
        self.destination = Path(destination).resolve()

        self.excluded_directory = (
            Path(excluded_directory).resolve()
            if excluded_directory
            else None
        )

    def is_excluded(self, path):

        try:
            resolved = path.resolve()

            if resolved == self.destination:
                return True

            if self.excluded_directory:
                if (
                    resolved == self.excluded_directory
                    or self.excluded_directory in resolved.parents
                ):
                    return True

        except OSError:
            return True

        return False

    def run(self):

        temporary_archive = self.destination.with_name(
            self.destination.name + ".tmp"
        )

        try:
            files = []

            for root, directories, filenames in os.walk(
                self.source,
                followlinks=False
            ):

                root_path = Path(root)

                directories[:] = [
                    folder
                    for folder in directories
                    if not (root_path / folder).is_symlink()
                    and not self.is_excluded(root_path / folder)
                ]

                for filename in filenames:

                    path = root_path / filename

                    try:
                        if path.is_symlink():
                            continue

                        if not path.is_file():
                            continue

                        if self.is_excluded(path):
                            continue

                        files.append(path)

                    except OSError:
                        continue

            total = max(len(files), 1)
            skipped = 0

            temporary_archive.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with zipfile.ZipFile(
                temporary_archive,
                "w",
                compression=zipfile.ZIP_DEFLATED,
                compresslevel=6
            ) as archive:

                for index, path in enumerate(files, start=1):

                    try:
                        archive_name = path.relative_to(
                            self.source.parent
                        )

                        archive.write(
                            path,
                            archive_name
                        )

                    except OSError:
                        skipped += 1

                    self.progress_changed.emit(
                        int(index / total * 90)
                    )

            with zipfile.ZipFile(
                temporary_archive,
                "r"
            ) as archive:

                bad_file = archive.testzip()

                if bad_file is not None:
                    raise RuntimeError(
                        f"Backup verification failed: {bad_file}"
                    )

            os.replace(
                temporary_archive,
                self.destination
            )

            self.progress_changed.emit(100)

            message = (
                f"Backup created successfully. "
                f"{len(files) - skipped} files included."
            )

            if skipped:
                message += f" {skipped} files could not be included."

            self.backup_finished.emit(
                str(self.destination) + "|" + message
            )

        except Exception as error:

            try:
                if temporary_archive.exists():
                    temporary_archive.unlink()
            except OSError:
                pass

            self.backup_failed.emit(str(error))


class BackupManager(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("backupManager")

        self.source_directory = ""
        self.worker = None

        self.backup_directory = (
            Path(__file__).resolve().parent.parent / "backups"
        )

        self.backup_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.setup_ui()
        self.refresh_backups()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(14)

        title = QLabel("Backup Manager")
        title.setObjectName("appTitle")

        subtitle = QLabel(
            "Create and manage local ZIP backups."
        )
        subtitle.setObjectName("appDescription")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        source_row = QHBoxLayout()

        self.source_input = QLineEdit()
        self.source_input.setReadOnly(True)
        self.source_input.setPlaceholderText(
            "Choose a folder to back up..."
        )

        browse_button = QPushButton("Browse")
        browse_button.clicked.connect(self.choose_source)

        source_row.addWidget(self.source_input, 1)
        source_row.addWidget(browse_button)

        layout.addLayout(source_row)

        self.create_button = QPushButton("Create Backup")
        self.create_button.clicked.connect(self.create_backup)

        layout.addWidget(self.create_button)

        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)

        layout.addWidget(self.progress)

        section = QLabel("AVAILABLE BACKUPS")
        section.setObjectName("sectionTitle")
        layout.addWidget(section)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels([
            "Backup File",
            "Size"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setAlternatingRowColors(True)

        layout.addWidget(self.table, 1)

        buttons = QHBoxLayout()

        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.refresh_backups)

        open_button = QPushButton("Open Backup Folder")
        open_button.clicked.connect(self.open_backup_folder)

        buttons.addWidget(refresh_button)
        buttons.addWidget(open_button)

        layout.addLayout(buttons)

        self.status_label = QLabel("BACKUP MANAGER READY")
        self.status_label.setObjectName("appStatus")

        layout.addWidget(self.status_label)

    def choose_source(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Folder to Back Up"
        )

        if folder:
            self.source_directory = folder
            self.source_input.setText(folder)

    def create_backup(self):

        if self.worker and self.worker.isRunning():
            return

        if not self.source_directory:
            QMessageBox.warning(
                self,
                "No Folder Selected",
                "Choose a folder before creating a backup."
            )
            return

        source = Path(self.source_directory)

        if not source.exists() or not source.is_dir():
            QMessageBox.warning(
                self,
                "Invalid Folder",
                "The selected folder is no longer available."
            )
            return

        source = source.resolve()
        backup_directory = self.backup_directory.resolve()

        if (
            backup_directory == source
            or source in backup_directory.parents
        ):
            QMessageBox.warning(
                self,
                "Invalid Backup Location",
                "The backup folder cannot be inside the selected "
                "source folder."
            )
            return

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        destination = (
            self.backup_directory
            / f"{source.name}_{timestamp}.zip"
        )

        self.create_button.setEnabled(False)
        self.progress.setValue(0)
        self.status_label.setText("CREATING BACKUP...")

        self.worker = BackupWorker(
            source,
            destination,
            self.backup_directory
        )

        self.worker.progress_changed.connect(
            self.progress.setValue
        )

        self.worker.backup_finished.connect(
            self.backup_completed
        )

        self.worker.backup_failed.connect(
            self.backup_failed
        )

        self.worker.finished.connect(
            self.worker_finished
        )

        self.worker.start()

    def backup_completed(self, result):

        path, message = result.split("|", 1)

        self.progress.setValue(100)
        self.status_label.setText("BACKUP COMPLETED")

        self.refresh_backups()

        QMessageBox.information(
            self,
            "Backup Complete",
            f"{message}\n\n{path}"
        )

    def backup_failed(self, message):

        self.status_label.setText("BACKUP FAILED")

        QMessageBox.warning(
            self,
            "Backup Error",
            message
        )

    def worker_finished(self):

        self.create_button.setEnabled(True)

    @staticmethod
    def format_size(size):

        units = ["B", "KB", "MB", "GB", "TB"]

        size = float(max(0, size))

        for unit in units:
            if size < 1024:
                return f"{size:.2f} {unit}"

            size /= 1024

        return f"{size:.2f} PB"

    def refresh_backups(self):

        self.table.setRowCount(0)

        try:
            backups = sorted(
                self.backup_directory.glob("*.zip"),
                key=lambda item: item.stat().st_mtime,
                reverse=True
            )

        except OSError as error:
            self.status_label.setText(
                f"BACKUP LIST ERROR / {error}"
            )
            return

        for backup in backups:

            try:
                if not backup.is_file():
                    continue

                size = backup.stat().st_size

            except OSError:
                continue

            row = self.table.rowCount()
            self.table.insertRow(row)

            name_item = QTableWidgetItem(backup.name)
            name_item.setData(
                256,
                str(backup)
            )

            self.table.setItem(row, 0, name_item)

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(self.format_size(size))
            )

        self.status_label.setText(
            f"{self.table.rowCount()} BACKUPS AVAILABLE"
        )

    def open_backup_folder(self):

        opened = QDesktopServices.openUrl(
            QUrl.fromLocalFile(
                str(self.backup_directory.resolve())
            )
        )

        if not opened:
            QMessageBox.warning(
                self,
                "Unable to Open Folder",
                "Novux could not open the backup directory."
            )

    def closeEvent(self, event):

        if self.worker and self.worker.isRunning():
            self.worker.wait()

        super().closeEvent(event)
