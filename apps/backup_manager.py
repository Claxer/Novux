import zipfile
from pathlib import Path
from datetime import datetime

from PySide6.QtCore import QThread, Signal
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

    def __init__(self, source, destination):
        super().__init__()

        self.source = Path(source)
        self.destination = Path(destination)

    def run(self):

        try:
            files = [
                path for path in self.source.rglob("*")
                if path.is_file() and not path.is_symlink()
            ]

            total = max(len(files), 1)

            with zipfile.ZipFile(
                self.destination,
                "w",
                compression=zipfile.ZIP_DEFLATED
            ) as archive:

                for index, path in enumerate(files, start=1):

                    try:
                        archive.write(
                            path,
                            path.relative_to(self.source.parent)
                        )
                    except OSError:
                        continue

                    progress = int(index / total * 100)
                    self.progress_changed.emit(progress)

            self.backup_finished.emit(
                str(self.destination)
            )

        except Exception as error:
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

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        destination = (
            self.backup_directory /
            f"{source.name}_{timestamp}.zip"
        )

        self.create_button.setEnabled(False)
        self.progress.setValue(0)
        self.status_label.setText("CREATING BACKUP...")

        self.worker = BackupWorker(
            source,
            destination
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

        self.worker.start()

    def backup_completed(self, path):

        self.create_button.setEnabled(True)
        self.progress.setValue(100)

        self.status_label.setText("BACKUP COMPLETED")

        self.refresh_backups()

        QMessageBox.information(
            self,
            "Backup Complete",
            f"Backup created successfully:\n{path}"
        )

    def backup_failed(self, message):

        self.create_button.setEnabled(True)

        self.status_label.setText("BACKUP FAILED")

        QMessageBox.warning(
            self,
            "Backup Error",
            message
        )

    def format_size(self, size):

        units = ["B", "KB", "MB", "GB"]

        for unit in units:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

        return f"{size:.2f} TB"

    def refresh_backups(self):

        self.table.setRowCount(0)

        for backup in sorted(
            self.backup_directory.glob("*.zip"),
            key=lambda item: item.stat().st_mtime,
            reverse=True
        ):

            row = self.table.rowCount()
            self.table.insertRow(row)

            try:
                size = backup.stat().st_size
            except OSError:
                size = 0

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(backup.name)
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(self.format_size(size))
            )

        self.status_label.setText(
            f"{self.table.rowCount()} BACKUPS AVAILABLE"
        )

    def open_backup_folder(self):

        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices

        QDesktopServices.openUrl(
            QUrl.fromLocalFile(str(self.backup_directory))
        )

    def closeEvent(self, event):

        if self.worker and self.worker.isRunning():
            self.worker.wait()

        super().closeEvent(event)
