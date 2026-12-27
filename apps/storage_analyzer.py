import os
import string

import psutil

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QComboBox, QProgressBar,
    QFrame, QFileDialog, QMessageBox,
    QTableWidget, QTableWidgetItem, QHeaderView
)

from apps.storage_scan_worker import StorageScanWorker


class StorageAnalyzer(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Novux Storage Analyzer")
        self.setObjectName("storageAnalyzer")
        self.setMinimumSize(760, 580)

        self.scan_worker = None
        self.closing = False

        self.setup_ui()
        self.refresh_drives()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 22, 24, 22)
        main_layout.setSpacing(14)

        title = QLabel("Storage Analyzer")
        title.setObjectName("storageTitle")

        description = QLabel(
            "Monitor disk usage and inspect folders "
            "that consume storage space."
        )
        description.setObjectName("storageDescription")
        description.setWordWrap(True)

        main_layout.addWidget(title)
        main_layout.addWidget(description)

        drive_frame = QFrame()
        drive_frame.setObjectName("storageCard")

        drive_layout = QVBoxLayout(drive_frame)
        drive_layout.setContentsMargins(16, 14, 16, 14)

        drive_heading = QLabel("DRIVE OVERVIEW")
        drive_heading.setObjectName("storageSectionTitle")

        drive_controls = QHBoxLayout()

        self.drive_combo = QComboBox()
        self.drive_combo.currentIndexChanged.connect(
            self.update_drive_info
        )

        self.refresh_button = QPushButton("Refresh Drives")
        self.refresh_button.clicked.connect(self.refresh_drives)

        drive_controls.addWidget(self.drive_combo, 1)
        drive_controls.addWidget(self.refresh_button)

        drive_layout.addWidget(drive_heading)
        drive_layout.addLayout(drive_controls)

        main_layout.addWidget(drive_frame)

        stats_layout = QGridLayout()
        stats_layout.setSpacing(12)

        self.total_value = self.create_stat_card(
            stats_layout, 0, 0, "TOTAL CAPACITY"
        )
        self.used_value = self.create_stat_card(
            stats_layout, 0, 1, "USED SPACE"
        )
        self.free_value = self.create_stat_card(
            stats_layout, 1, 0, "FREE SPACE"
        )
        self.usage_value = self.create_stat_card(
            stats_layout, 1, 1, "USAGE"
        )

        main_layout.addLayout(stats_layout)

        usage_frame = QFrame()
        usage_frame.setObjectName("storageCard")

        usage_layout = QVBoxLayout(usage_frame)
        usage_layout.setContentsMargins(16, 14, 16, 14)

        usage_heading = QLabel("DISK SPACE UTILIZATION")
        usage_heading.setObjectName("storageSectionTitle")

        self.usage_bar = QProgressBar()
        self.usage_bar.setRange(0, 100)
        self.usage_bar.setValue(0)
        self.usage_bar.setFormat("%p% used")
        self.usage_bar.setMinimumHeight(22)

        self.drive_status = QLabel("Select a drive.")
        self.drive_status.setObjectName("storageMuted")

        usage_layout.addWidget(usage_heading)
        usage_layout.addWidget(self.usage_bar)
        usage_layout.addWidget(self.drive_status)

        main_layout.addWidget(usage_frame)

        scan_frame = QFrame()
        scan_frame.setObjectName("storageCard")

        scan_layout = QVBoxLayout(scan_frame)
        scan_layout.setContentsMargins(16, 14, 16, 14)

        scan_heading = QLabel("FOLDER SCANNER")
        scan_heading.setObjectName("storageSectionTitle")

        scan_description = QLabel(
            "Select a folder to calculate its size and find large files."
        )
        scan_description.setObjectName("storageMuted")
        scan_description.setWordWrap(True)

        scan_controls = QHBoxLayout()

        self.folder_path_label = QLabel("No folder selected")
        self.folder_path_label.setObjectName("storageMuted")
        self.folder_path_label.setWordWrap(True)

        self.scan_button = QPushButton("Choose Folder and Scan")
        self.scan_button.clicked.connect(self.choose_folder)

        scan_controls.addWidget(self.folder_path_label, 1)
        scan_controls.addWidget(self.scan_button)

        self.scan_progress = QProgressBar()
        self.scan_progress.setRange(0, 100)
        self.scan_progress.setValue(0)
        self.scan_progress.setTextVisible(False)
        self.scan_progress.setFixedHeight(8)

        self.scan_status = QLabel("Ready to scan.")
        self.scan_status.setObjectName("storageMuted")

        scan_layout.addWidget(scan_heading)
        scan_layout.addWidget(scan_description)
        scan_layout.addLayout(scan_controls)
        scan_layout.addWidget(self.scan_progress)
        scan_layout.addWidget(self.scan_status)

        main_layout.addWidget(scan_frame)

        files_heading = QLabel("LARGEST FILES")
        files_heading.setObjectName("storageSectionTitle")

        self.files_table = QTableWidget(0, 3)
        self.files_table.setHorizontalHeaderLabels([
            "File Name", "Size", "Location"
        ])
        self.configure_table(self.files_table)

        main_layout.addWidget(files_heading)
        main_layout.addWidget(self.files_table, 1)

        folders_heading = QLabel("FOLDER SIZE BREAKDOWN")
        folders_heading.setObjectName("storageSectionTitle")

        self.folders_table = QTableWidget(0, 2)
        self.folders_table.setHorizontalHeaderLabels([
            "Folder", "Total Size"
        ])
        self.configure_table(self.folders_table)

        main_layout.addWidget(folders_heading)
        main_layout.addWidget(self.folders_table, 1)

        self.setStyleSheet("""
            QWidget#storageAnalyzer {
                background-color: #0B1020;
                color: #E8EEFF;
                font-family: Segoe UI;
                font-size: 10pt;
            }

            QLabel#storageTitle {
                color: #E8EEFF;
                font-size: 23pt;
                font-weight: 600;
            }

            QLabel#storageDescription,
            QLabel#storageMuted {
                color: #9AA8C7;
            }

            QFrame#storageCard {
                background-color: #131B2F;
                border: 1px solid #263653;
                border-radius: 12px;
            }

            QLabel#storageSectionTitle {
                color: #48DDF5;
                font-weight: 600;
            }

            QLabel#storageStatValue {
                color: #E8EEFF;
                font-size: 17pt;
                font-weight: 600;
            }

            QLabel#storageStatLabel {
                color: #9AA8C7;
                font-size: 8pt;
                font-weight: 600;
            }

            QComboBox, QPushButton {
                background-color: #1B2942;
                color: #E8EEFF;
                border: 1px solid #304565;
                border-radius: 7px;
                padding: 8px 12px;
            }

            QPushButton:hover {
                background-color: #263B5E;
                border-color: #48DDF5;
            }

            QPushButton:disabled {
                color: #71809D;
                background-color: #172137;
            }

            QProgressBar {
                background-color: #202D45;
                color: #E8EEFF;
                border: none;
                border-radius: 6px;
                text-align: center;
            }

            QProgressBar::chunk {
                background-color: #48DDF5;
                border-radius: 6px;
            }

            QTableWidget {
                background-color: #131B2F;
                alternate-background-color: #172137;
                color: #E8EEFF;
                border: 1px solid #263653;
                border-radius: 8px;
                gridline-color: #263653;
                selection-background-color: #24445C;
            }

            QHeaderView::section {
                background-color: #1B2942;
                color: #48DDF5;
                padding: 8px;
                border: none;
                font-weight: 600;
            }
        """)

    # ==========================================
    # UI HELPERS
    # ==========================================

    def create_stat_card(self, layout, row, column, heading):
        card = QFrame()
        card.setObjectName("storageCard")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 12, 16, 12)

        label = QLabel(heading)
        label.setObjectName("storageStatLabel")

        value = QLabel("--")
        value.setObjectName("storageStatValue")

        card_layout.addWidget(label)
        card_layout.addWidget(value)

        layout.addWidget(card, row, column)
        return value

    def configure_table(self, table):
        table.setAlternatingRowColors(True)
        table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        table.verticalHeader().setVisible(False)
        table.setSortingEnabled(True)

        header = table.horizontalHeader()

        if table.columnCount() == 3:
            header.setSectionResizeMode(
                0, QHeaderView.ResizeMode.ResizeToContents
            )
            header.setSectionResizeMode(
                1, QHeaderView.ResizeMode.ResizeToContents
            )
            header.setSectionResizeMode(
                2, QHeaderView.ResizeMode.Stretch
            )
        else:
            header.setSectionResizeMode(
                0, QHeaderView.ResizeMode.ResizeToContents
            )
            header.setSectionResizeMode(
                1, QHeaderView.ResizeMode.Stretch
            )

    @staticmethod
    def format_size(size):
        size = float(size)

        for unit in ("B", "KB", "MB", "GB", "TB"):
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

        return f"{size:.2f} PB"

    # ==========================================
    # DRIVE MANAGEMENT
    # ==========================================

    def refresh_drives(self):
        previous_drive = self.drive_combo.currentData()

        self.drive_combo.blockSignals(True)
        self.drive_combo.clear()

        drives = []

        try:
            partitions = psutil.disk_partitions(all=False)

            for partition in partitions:
                mountpoint = partition.mountpoint

                try:
                    usage = psutil.disk_usage(mountpoint)

                    drives.append({
                        "device": partition.device,
                        "mountpoint": mountpoint,
                        "total": usage.total,
                    })

                except (OSError, PermissionError):
                    continue

        except (OSError, RuntimeError):
            drives = []

        if not drives:
            for letter in string.ascii_uppercase:
                mountpoint = f"{letter}:\\"

                if not os.path.exists(mountpoint):
                    continue

                try:
                    usage = psutil.disk_usage(mountpoint)

                    drives.append({
                        "device": mountpoint,
                        "mountpoint": mountpoint,
                        "total": usage.total,
                    })

                except (OSError, PermissionError):
                    continue

        for drive in drives:
            label = (
                f"{drive['device']} "
                f"({self.format_size(drive['total'])})"
            )

            self.drive_combo.addItem(
                label, drive["mountpoint"]
            )

        if previous_drive:
            index = self.drive_combo.findData(previous_drive)

            if index >= 0:
                self.drive_combo.setCurrentIndex(index)

        self.drive_combo.blockSignals(False)
        self.update_drive_info()

    def update_drive_info(self):
        mountpoint = self.drive_combo.currentData()

        if not mountpoint:
            self.total_value.setText("--")
            self.used_value.setText("--")
            self.free_value.setText("--")
            self.usage_value.setText("--")
            self.usage_bar.setValue(0)
            self.drive_status.setText(
                "No accessible drives were found."
            )
            return

        try:
            usage = psutil.disk_usage(mountpoint)

            self.total_value.setText(
                self.format_size(usage.total)
            )
            self.used_value.setText(
                self.format_size(usage.used)
            )
            self.free_value.setText(
                self.format_size(usage.free)
            )
            self.usage_value.setText(
                f"{usage.percent:.1f}%"
            )

            self.usage_bar.setValue(round(usage.percent))

            self.drive_status.setText(
                f"{mountpoint} | {usage.percent:.1f}% used"
            )

        except (OSError, PermissionError) as error:
            self.drive_status.setText(
                f"Unable to read drive: {error}"
            )

    # ==========================================
    # FOLDER SCANNING
    # ==========================================

    def choose_folder(self):
        if self.scan_worker is not None:
            if self.scan_worker.isRunning():
                return

        folder = QFileDialog.getExistingDirectory(
            self,
            "Choose a Folder to Analyze",
            os.path.expanduser("~")
        )

        if folder:
            self.start_folder_scan(folder)

    def start_folder_scan(self, folder):
        self.folder_path_label.setText(folder)

        self.files_table.setRowCount(0)
        self.folders_table.setRowCount(0)

        self.scan_button.setEnabled(False)
        self.scan_button.setText("Scanning...")
        self.refresh_button.setEnabled(False)

        self.scan_progress.setRange(0, 0)
        self.scan_status.setText(
            "Scanning folder contents..."
        )

        self.scan_worker = StorageScanWorker(folder)

        self.scan_worker.progress_changed.connect(
            self.update_scan_progress
        )
        self.scan_worker.scan_finished.connect(
            self.display_scan_results
        )
        self.scan_worker.scan_failed.connect(
            self.handle_scan_error
        )
        self.scan_worker.finished.connect(
            self.finish_scan
        )

        self.scan_worker.start()

    def update_scan_progress(self, message):
        self.scan_status.setText(str(message))

    def display_scan_results(self, result):
        self.files_table.setSortingEnabled(False)
        self.folders_table.setSortingEnabled(False)

        self.files_table.setRowCount(0)
        self.folders_table.setRowCount(0)

        self.scan_status.setText(
            f"Completed: {result['total_files']:,} files, "
            f"{result['total_folders']:,} folders, "
            f"{self.format_size(result['total_size'])}"
        )

        for file_info in result.get("largest_files", []):
            row = self.files_table.rowCount()
            self.files_table.insertRow(row)

            name_item = QTableWidgetItem(file_info["name"])
            size_item = QTableWidgetItem(
                self.format_size(file_info["size"])
            )
            path_item = QTableWidgetItem(file_info["path"])
            path_item.setToolTip(file_info["path"])

            size_item.setData(
                Qt.ItemDataRole.UserRole,
                int(file_info["size"])
            )

            self.files_table.setItem(row, 0, name_item)
            self.files_table.setItem(row, 1, size_item)
            self.files_table.setItem(row, 2, path_item)

        for folder_name, folder_size in result.get(
            "folder_sizes", []
        ):
            row = self.folders_table.rowCount()
            self.folders_table.insertRow(row)

            name_item = QTableWidgetItem(str(folder_name))
            size_item = QTableWidgetItem(
                self.format_size(folder_size)
            )

            size_item.setData(
                Qt.ItemDataRole.UserRole,
                int(folder_size)
            )

            self.folders_table.setItem(row, 0, name_item)
            self.folders_table.setItem(row, 1, size_item)

        self.files_table.setSortingEnabled(True)
        self.folders_table.setSortingEnabled(True)

    def handle_scan_error(self, message):
        self.scan_status.setText(
            "The folder scan could not be completed."
        )

        QMessageBox.warning(
            self,
            "Storage Scan Error",
            str(message)
        )

    def finish_scan(self):
        self.scan_progress.setRange(0, 100)
        self.scan_progress.setValue(100)

        self.scan_button.setEnabled(True)
        self.scan_button.setText("Choose Folder and Scan")
        self.refresh_button.setEnabled(True)

        worker = self.scan_worker
        self.scan_worker = None

        if worker is not None:
            worker.deleteLater()

    # ==========================================
    # CLEANUP
    # ==========================================

    def closeEvent(self, event):
        worker = self.scan_worker

        if worker is not None and worker.isRunning():
            self.scan_status.setText(
                "Waiting for the current scan to finish..."
            )
            worker.wait()

        self.scan_worker = None
        super().closeEvent(event)
