import os
import sys

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox,
)

if sys.platform == "win32":
    import winreg
else:
    winreg = None


class StartupManager(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Novux Startup Manager")
        self.setObjectName("startupManager")
        self.setMinimumSize(760, 520)

        self.startup_entries = []

        self.setup_ui()
        self.refresh_entries()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 22, 24, 22)
        layout.setSpacing(14)

        title = QLabel("Startup Manager")
        title.setObjectName("startupTitle")

        description = QLabel(
            "Inspect applications configured to start "
            "automatically when Windows starts."
        )
        description.setObjectName("startupDescription")
        description.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(description)

        info = QLabel(
            "READ-ONLY MODE  •  Windows startup settings are not modified."
        )
        info.setObjectName("startupInfo")
        info.setWordWrap(True)

        layout.addWidget(info)

        controls = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search startup applications..."
        )

        self.search_input.textChanged.connect(
            self.filter_entries
        )

        self.refresh_button = QPushButton("Refresh")
        self.refresh_button.clicked.connect(
            self.refresh_entries
        )

        controls.addWidget(self.search_input, 1)
        controls.addWidget(self.refresh_button)

        layout.addLayout(controls)

        self.summary_label = QLabel("No entries loaded.")
        self.summary_label.setObjectName("startupMuted")

        layout.addWidget(self.summary_label)

        self.entries_table = QTableWidget(0, 4)

        self.entries_table.setHorizontalHeaderLabels([
            "Application",
            "Source",
            "Command / Location",
            "Type"
        ])

        self.entries_table.setAlternatingRowColors(True)
        self.entries_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.entries_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.entries_table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.entries_table.verticalHeader().setVisible(False)

        header = self.entries_table.horizontalHeader()

        header.setSectionResizeMode(
            0, QHeaderView.ResizeMode.ResizeToContents
        )

        header.setSectionResizeMode(
            1, QHeaderView.ResizeMode.ResizeToContents
        )

        header.setSectionResizeMode(
            2, QHeaderView.ResizeMode.Stretch
        )

        header.setSectionResizeMode(
            3, QHeaderView.ResizeMode.ResizeToContents
        )

        layout.addWidget(self.entries_table, 1)

        bottom = QHBoxLayout()

        self.open_location_button = QPushButton(
            "Open Selected Location"
        )

        self.open_location_button.clicked.connect(
            self.open_selected_location
        )

        self.open_location_button.setEnabled(False)

        self.entries_table.itemSelectionChanged.connect(
            self.update_selection_controls
        )

        bottom.addWidget(self.open_location_button)
        bottom.addStretch()

        layout.addLayout(bottom)

        self.setStyleSheet("""
            QWidget#startupManager {
                background-color: #0B1020;
                color: #E8EEFF;
                font-family: Segoe UI;
                font-size: 10pt;
            }

            QLabel#startupTitle {
                color: #E8EEFF;
                font-size: 23pt;
                font-weight: 600;
            }

            QLabel#startupDescription {
                color: #9AA8C7;
            }

            QLabel#startupInfo {
                color: #48DDF5;
                background-color: #132B3B;
                border: 1px solid #24516A;
                border-radius: 8px;
                padding: 10px;
            }

            QLabel#startupMuted {
                color: #9AA8C7;
            }

            QLineEdit, QPushButton {
                background-color: #1B2942;
                color: #E8EEFF;
                border: 1px solid #304565;
                border-radius: 7px;
                padding: 9px 12px;
            }

            QLineEdit:focus {
                border-color: #48DDF5;
            }

            QPushButton:hover {
                background-color: #263B5E;
                border-color: #48DDF5;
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
                padding: 9px;
                border: none;
                font-weight: 600;
            }
        """)

    # ==========================================
    # ENTRY COLLECTION
    # ==========================================

    def refresh_entries(self):

        self.startup_entries = []

        if sys.platform != "win32":
            self.summary_label.setText(
                "Startup inspection is currently supported on Windows."
            )
            self.display_entries(self.startup_entries)
            return

        self.read_registry_entries()
        self.read_startup_folders()

        self.startup_entries.sort(
            key=lambda item: item["name"].lower()
        )

        self.display_entries(self.startup_entries)

    def add_entry(self, name, source, command, entry_type):

        self.startup_entries.append({
            "name": str(name),
            "source": str(source),
            "command": str(command),
            "type": str(entry_type)
        })

    # ==========================================
    # WINDOWS REGISTRY
    # ==========================================

    def read_registry_entries(self):

        registry_locations = [
            (
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                "Current User"
            ),
            (
                winreg.HKEY_LOCAL_MACHINE,
                r"Software\Microsoft\Windows\CurrentVersion\Run",
                "All Users"
            ),
            (
                winreg.HKEY_LOCAL_MACHINE,
                r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run",
                "All Users (32-bit)"
            )
        ]

        for root, registry_path, source_name in registry_locations:

            try:
                with winreg.OpenKey(
                    root,
                    registry_path,
                    0,
                    winreg.KEY_READ
                ) as key:

                    index = 0

                    while True:
                        try:
                            name, command, value_type = (
                                winreg.EnumValue(key, index)
                            )

                            self.add_entry(
                                name,
                                source_name,
                                command,
                                "Registry"
                            )

                            index += 1

                        except OSError:
                            break

            except OSError:
                continue

    # ==========================================
    # STARTUP FOLDERS
    # ==========================================

    def read_startup_folders(self):

        startup_directories = []

        appdata = os.environ.get("APPDATA")
        program_data = os.environ.get("PROGRAMDATA")

        if appdata:
            startup_directories.append((
                Path(appdata)
                / "Microsoft"
                / "Windows"
                / "Start Menu"
                / "Programs"
                / "Startup",
                "Current User"
            ))

        if program_data:
            startup_directories.append((
                Path(program_data)
                / "Microsoft"
                / "Windows"
                / "Start Menu"
                / "Programs"
                / "Startup",
                "All Users"
            ))

        for directory, source_name in startup_directories:

            if not directory.exists():
                continue

            try:
                for item in directory.iterdir():

                    self.add_entry(
                        item.name,
                        source_name,
                        str(item),
                        "Startup Folder"
                    )

            except OSError:
                continue

    # ==========================================
    # DISPLAY
    # ==========================================

    def display_entries(self, entries):

        self.entries_table.setRowCount(0)

        for entry in entries:

            row = self.entries_table.rowCount()
            self.entries_table.insertRow(row)

            values = [
                entry["name"],
                entry["source"],
                entry["command"],
                entry["type"]
            ]

            for column, value in enumerate(values):

                item = QTableWidgetItem(value)
                item.setToolTip(value)

                self.entries_table.setItem(
                    row,
                    column,
                    item
                )

        self.summary_label.setText(
            f"{len(entries)} startup entries displayed. "
            f"Windows startup configuration is unchanged."
        )

    # ==========================================
    # SEARCH
    # ==========================================

    def filter_entries(self, query):

        query = query.strip().lower()

        if not query:
            self.display_entries(self.startup_entries)
            return

        filtered = []

        for entry in self.startup_entries:

            searchable = " ".join([
                entry["name"],
                entry["source"],
                entry["command"],
                entry["type"]
            ]).lower()

            if query in searchable:
                filtered.append(entry)

        self.display_entries(filtered)

    # ==========================================
    # SELECTION
    # ==========================================

    def update_selection_controls(self):

        self.open_location_button.setEnabled(
            self.entries_table.currentRow() >= 0
        )

    def open_selected_location(self):

        row = self.entries_table.currentRow()

        if row < 0:
            return

        command_item = self.entries_table.item(row, 2)

        if command_item is None:
            return

        location = command_item.text().strip()

        if not location:
            QMessageBox.information(
                self,
                "Startup Manager",
                "No location is available for this entry."
            )
            return

        # Registry commands are command lines, not necessarily paths.
        if self.entries_table.item(row, 3).text() == "Registry":

            QMessageBox.information(
                self,
                "Startup Entry",
                "This entry comes from the Windows Registry.\n\n"
                "Its command is:\n"
                f"{location}\n\n"
                "The command is displayed for inspection only."
            )
            return

        path = Path(location)

        if not path.exists():
            QMessageBox.warning(
                self,
                "Location Not Found",
                "The selected startup item no longer exists."
            )
            return

        opened = QDesktopServices.openUrl(
            QUrl.fromLocalFile(str(path.parent))
        )

        if not opened:
            QMessageBox.warning(
                self,
                "Unable to Open",
                "Windows could not open the selected location."
            )
