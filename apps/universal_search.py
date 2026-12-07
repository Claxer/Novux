import os
from pathlib import Path

from PySide6.QtCore import Qt, QThread, QTimer, Signal, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QSizePolicy,
)


class FileSearchWorker(QThread):

    results_ready = Signal(int, list)

    def __init__(self, query, search_id):
        super().__init__()

        self.query = query.lower().strip()
        self.search_id = search_id

    def run(self):

        results = []
        home = Path.home()

        search_locations = [
            home / "Desktop",
            home / "Documents",
            home / "Downloads",
            home / "Pictures",
            home / "Videos",
            home / "Music",
        ]

        scanned = 0
        max_scanned = 12000
        max_results = 30

        for location in search_locations:

            if not location.exists():
                continue

            try:

                for root, directories, files in os.walk(location):

                    if scanned >= max_scanned:
                        break

                    directories[:] = [
                        directory
                        for directory in directories
                        if not directory.startswith(".")
                    ]

                    for name in directories + files:

                        scanned += 1

                        if self.query in name.lower():

                            full_path = Path(root) / name

                            results.append({
                                "name": name,
                                "path": str(full_path),
                                "type": (
                                    "Folder"
                                    if full_path.is_dir()
                                    else "File"
                                )
                            })

                        if (
                            len(results) >= max_results
                            or scanned >= max_scanned
                        ):
                            break

                    if (
                        len(results) >= max_results
                        or scanned >= max_scanned
                    ):
                        break

            except (PermissionError, OSError):
                continue

            if len(results) >= max_results:
                break

        self.results_ready.emit(
            self.search_id,
            results
        )


class UniversalSearch(QWidget):

    app_selected = Signal(str)
    file_selected = Signal(str)

    APPLICATIONS = [
        {
            "name": "Dashboard",
            "description": "Novux desktop overview",
            "app_id": "home",
            "icon": "⌂",
        },
        {
            "name": "Application Launcher",
            "description": "Browse installed applications",
            "app_id": "launcher",
            "icon": "▦",
        },
        {
            "name": "Quick Settings",
            "description": "Access desktop quick settings",
            "app_id": "quick_settings",
            "icon": "☷",
        },
        {
            "name": "File Manager",
            "description": "Browse files and folders",
            "app_id": "files",
            "icon": "▤",
        },
        {
            "name": "Terminal",
            "description": "Run system commands",
            "app_id": "terminal",
            "icon": ">_",
        },
        {
            "name": "Process Manager",
            "description": "Manage running processes",
            "app_id": "processes",
            "icon": "⚙",
        },
        {
            "name": "System Monitor",
            "description": "Monitor CPU, RAM and storage",
            "app_id": "monitor",
            "icon": "◉",
        },
        {
            "name": "System Information",
            "description": "View hardware and OS details",
            "app_id": "system_info",
            "icon": "ⓘ",
        },
        {
            "name": "Settings",
            "description": "Configure your Novux environment",
            "app_id": "settings",
            "icon": "⚙",
        },
        {
            "name": "Notification Center",
            "description": "View system notifications",
            "app_id": "notifications",
            "icon": "♢",
        },
        {
            "name": "Universal Search",
            "description": "Search applications and files",
            "app_id": "universal_search",
            "icon": "⌕",
        },
    ]

    def __init__(self):

        super().__init__()

        self.setObjectName("universalSearch")
        self.setWindowTitle("Novux Search")
        self.setMinimumSize(600, 420)
        self.resize(720, 560)

        self.search_id = 0
        self.pending_query = ""
        self.pending_search_id = 0
        self.workers = []

        self.search_timer = QTimer(self)
        self.search_timer.setSingleShot(True)

        self.setup_ui()
        self.setup_connections()
        self.apply_search_style()

        self.show_suggestions()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            22, 22, 22, 22
        )

        main_layout.setSpacing(14)

        header_layout = QHBoxLayout()

        title_layout = QVBoxLayout()

        self.title_label = QLabel(
            "NOVUX SEARCH"
        )

        self.title_label.setObjectName(
            "searchTitle"
        )

        self.subtitle_label = QLabel(
            "Search applications, files and folders"
        )

        self.subtitle_label.setObjectName(
            "searchSubtitle"
        )

        title_layout.addWidget(self.title_label)
        title_layout.addWidget(self.subtitle_label)

        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        self.close_button = QPushButton("✕")
        self.close_button.setObjectName(
            "searchCloseButton"
        )

        self.close_button.setFixedSize(36, 36)

        header_layout.addWidget(
            self.close_button
        )

        main_layout.addLayout(header_layout)

        self.search_input = QLineEdit()

        self.search_input.setObjectName(
            "searchInput"
        )

        self.search_input.setPlaceholderText(
            "Search Novux applications, files or folders..."
        )

        self.search_input.setClearButtonEnabled(
            True
        )

        self.search_input.setMinimumHeight(52)

        main_layout.addWidget(
            self.search_input
        )

        self.results_label = QLabel(
            "SUGGESTED APPLICATIONS"
        )

        self.results_label.setObjectName(
            "searchSectionTitle"
        )

        main_layout.addWidget(
            self.results_label
        )

        self.results_list = QListWidget()

        self.results_list.setObjectName(
            "searchResults"
        )

        self.results_list.setSpacing(5)

        self.results_list.setSelectionMode(
            QListWidget.SelectionMode.SingleSelection
        )

        self.results_list.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        main_layout.addWidget(
            self.results_list
        )

        footer_layout = QHBoxLayout()

        self.status_label = QLabel(
            "Start typing to search"
        )

        self.status_label.setObjectName(
            "searchStatus"
        )

        self.shortcut_label = QLabel(
            "ENTER  Open     ESC  Close"
        )

        self.shortcut_label.setObjectName(
            "searchShortcut"
        )

        footer_layout.addWidget(
            self.status_label
        )

        footer_layout.addStretch()

        footer_layout.addWidget(
            self.shortcut_label
        )

        main_layout.addLayout(footer_layout)

    # ==========================================
    # STYLE
    # ==========================================

    def apply_search_style(self):

        self.setStyleSheet("""
            QWidget#universalSearch {
                background-color: #0B1020;
                color: #E8EEFF;
                border: 1px solid #263650;
                border-radius: 14px;
                font-family: "Segoe UI";
            }

            QLabel#searchTitle {
                color: #48DDF5;
                font-size: 19px;
                font-weight: bold;
                letter-spacing: 2px;
            }

            QLabel#searchSubtitle {
                color: #8998B5;
                font-size: 11px;
            }

            QPushButton#searchCloseButton {
                background-color: #18243A;
                color: #AAB8D0;
                border: 1px solid #293B59;
                border-radius: 8px;
                font-size: 15px;
            }

            QPushButton#searchCloseButton:hover {
                background-color: #263650;
                color: #FFFFFF;
            }

            QLineEdit#searchInput {
                background-color: #111B2E;
                color: #E8EEFF;
                border: 1px solid #29405F;
                border-radius: 10px;
                padding: 12px 15px;
                font-size: 14px;
                selection-background-color: #287FA0;
            }

            QLineEdit#searchInput:focus {
                border: 1px solid #48DDF5;
            }

            QLabel#searchSectionTitle {
                color: #48DDF5;
                font-size: 10px;
                font-weight: bold;
                letter-spacing: 1.5px;
            }

            QListWidget#searchResults {
                background-color: #0E1728;
                border: 1px solid #1D2C43;
                border-radius: 10px;
                padding: 7px;
                outline: none;
            }

            QListWidget#searchResults::item {
                color: #E8EEFF;
                background-color: #131F33;
                border: 1px solid transparent;
                border-radius: 7px;
                padding: 12px;
                min-height: 42px;
                font-size: 12px;
            }

            QListWidget#searchResults::item:hover {
                background-color: #192B43;
                border: 1px solid #294A65;
            }

            QListWidget#searchResults::item:selected {
                background-color: #17384A;
                border: 1px solid #48DDF5;
                color: #FFFFFF;
            }

            QLabel#searchStatus {
                color: #7F91AD;
                font-size: 10px;
            }

            QLabel#searchShortcut {
                color: #62738E;
                font-size: 10px;
            }
        """)

    # ==========================================
    # CONNECTIONS
    # ==========================================

    def setup_connections(self):

        self.search_input.textChanged.connect(
            self.schedule_search
        )

        self.search_input.returnPressed.connect(
            self.open_first_result
        )

        self.results_list.itemActivated.connect(
            self.open_selected_result
        )

        self.close_button.clicked.connect(
            self.hide
        )

        self.search_timer.timeout.connect(
            self.run_scheduled_search
        )

    # ==========================================
    # SHOW EVENT
    # ==========================================

    def showEvent(self, event):

        super().showEvent(event)

        self.search_input.setFocus()
        self.search_input.selectAll()

        if not self.search_input.text():
            self.show_suggestions()

    # ==========================================
    # KEYBOARD INPUT
    # ==========================================

    def keyPressEvent(self, event):

        if event.key() == Qt.Key.Key_Escape:

            self.hide()
            event.accept()
            return

        super().keyPressEvent(event)

    # ==========================================
    # SEARCH DEBOUNCING
    # ==========================================

    def schedule_search(self, text):

        self.search_id += 1

        self.pending_search_id = self.search_id
        self.pending_query = text.strip()

        self.search_timer.stop()

        if not self.pending_query:

            self.show_suggestions()
            return

        self.results_list.clear()

        self.results_label.setText(
            "SEARCH RESULTS"
        )

        self.status_label.setText(
            "Preparing search..."
        )

        self.search_timer.start(350)

    def run_scheduled_search(self):

        if not self.pending_query:
            return

        self.perform_search(
            self.pending_query,
            self.pending_search_id
        )

    # ==========================================
    # PERFORM SEARCH
    # ==========================================

    def perform_search(self, query, search_id):

        self.results_list.clear()

        query_lower = query.lower()

        application_results = []

        for app in self.APPLICATIONS:

            searchable = (
                app["name"] + " " +
                app["description"] + " " +
                app["app_id"]
            ).lower()

            if query_lower in searchable:

                application_results.append(app)

        for app in application_results:

            self.add_result(
                icon=app["icon"],
                name=app["name"],
                description=app["description"],
                result_type="Application",
                result_value=app["app_id"]
            )

        worker = FileSearchWorker(
            query,
            search_id
        )

        worker.results_ready.connect(
            self.display_file_results
        )

        worker.finished.connect(
            lambda worker=worker:
            self.cleanup_worker(worker)
        )

        self.workers.append(worker)
        worker.start()

        self.status_label.setText(
            f"{len(application_results)} application(s) found. Searching files..."
        )

    # ==========================================
    # DISPLAY FILE RESULTS
    # ==========================================

    def display_file_results(self, search_id, results):

        if search_id != self.search_id:
            return

        for result in results:

            self.add_result(
                icon=(
                    "▣"
                    if result["type"] == "Folder"
                    else "▤"
                ),
                name=result["name"],
                description=result["path"],
                result_type=result["type"],
                result_value=result["path"]
            )

        count = self.results_list.count()

        if count == 0:

            self.status_label.setText(
                "No matching applications or files found."
            )

        else:

            self.status_label.setText(
                f"{count} result(s) found"
            )

            self.results_list.setCurrentRow(0)

        self.results_label.setText(
            "SEARCH RESULTS"
        )

    # ==========================================
    # ADD RESULT
    # ==========================================

    def add_result(
        self,
        icon,
        name,
        description,
        result_type,
        result_value
    ):

        item = QListWidgetItem()

        item.setText(
            f"{icon}   {name}\n"
            f"       {description}"
        )

        item.setData(
            Qt.ItemDataRole.UserRole,
            result_type
        )

        item.setData(
            Qt.ItemDataRole.UserRole + 1,
            result_value
        )

        item.setSizeHint(
            item.sizeHint()
        )

        self.results_list.addItem(item)

    # ==========================================
    # SUGGESTED APPLICATIONS
    # ==========================================

    def show_suggestions(self):

        self.results_list.clear()

        self.results_label.setText(
            "SUGGESTED APPLICATIONS"
        )

        for app in self.APPLICATIONS[:6]:

            self.add_result(
                icon=app["icon"],
                name=app["name"],
                description=app["description"],
                result_type="Application",
                result_value=app["app_id"]
            )

        self.status_label.setText(
            "Start typing to search"
        )

    # ==========================================
    # OPEN SELECTED RESULT
    # ==========================================

    def open_first_result(self):

        if self.results_list.count() == 0:
            return

        item = self.results_list.currentItem()

        if item is None:
            self.results_list.setCurrentRow(0)
            item = self.results_list.currentItem()

        self.open_selected_result(item)

    def open_selected_result(self, item):

        if item is None:
            return

        result_type = item.data(
            Qt.ItemDataRole.UserRole
        )

        result_value = item.data(
            Qt.ItemDataRole.UserRole + 1
        )

        if result_type == "Application":

            self.app_selected.emit(
                result_value
            )

        elif result_type in ("File", "Folder"):

            self.file_selected.emit(
                result_value
            )

    # ==========================================
    # WORKER CLEANUP
    # ==========================================

    def cleanup_worker(self, worker):

        if worker in self.workers:
            self.workers.remove(worker)
