import os
from pathlib import Path

from PySide6.QtCore import Qt, QThread, QTimer, Signal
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
    QComboBox,
)


class FileSearchWorker(QThread):

    results_ready = Signal(int, list)

    def __init__(self, query, search_id):
        super().__init__()

        self.query = query.casefold().strip()
        self.search_id = search_id

        self.locations = [
            Path.home() / "Desktop",
            Path.home() / "Documents",
            Path.home() / "Downloads",
            Path.home() / "Pictures",
            Path.home() / "Videos",
            Path.home() / "Music",
        ]

        self.max_scanned = 12000
        self.max_results = 30

    def run(self):
        results = []
        scanned = 0

        for location in self.locations:
            if self.isInterruptionRequested():
                break

            if not location.exists():
                continue

            try:
                for root, directories, files in os.walk(location):
                    if self.isInterruptionRequested():
                        break

                    if scanned >= self.max_scanned:
                        break

                    directories[:] = [
                        directory
                        for directory in directories
                        if not directory.startswith(".")
                    ]

                    # Search folders and files without repeatedly
                    # checking their type through filesystem calls.

                    for name in directories:
                        if self.isInterruptionRequested():
                            break

                        scanned += 1

                        if self.query in name.casefold():
                            results.append({
                                "name": name,
                                "path": str(Path(root) / name),
                                "type": "Folder",
                            })

                        if (
                            scanned >= self.max_scanned
                            or len(results) >= self.max_results
                        ):
                            break

                    if (
                        self.isInterruptionRequested()
                        or scanned >= self.max_scanned
                        or len(results) >= self.max_results
                    ):
                        break

                    for name in files:
                        if self.isInterruptionRequested():
                            break

                        scanned += 1

                        if self.query in name.casefold():
                            results.append({
                                "name": name,
                                "path": str(Path(root) / name),
                                "type": "File",
                            })

                        if (
                            scanned >= self.max_scanned
                            or len(results) >= self.max_results
                        ):
                            break

                    if (
                        self.isInterruptionRequested()
                        or scanned >= self.max_scanned
                        or len(results) >= self.max_results
                    ):
                        break

            except (PermissionError, OSError):
                continue

            if (
                self.isInterruptionRequested()
                or len(results) >= self.max_results
                or scanned >= self.max_scanned
            ):
                break

        if not self.isInterruptionRequested():
            self.results_ready.emit(self.search_id, results)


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
            "name": "Security Center",
            "description": "Review Windows protection and firewall status",
            "app_id": "security",
            "icon": "⛨",
        },
        {
            "name": "Storage Analyzer",
            "description": "Analyze drives, folders and large files",
            "app_id": "storage",
            "icon": "▧",
        },
        {
            "name": "Startup Manager",
            "description": "Inspect applications that start with Windows",
            "app_id": "startup",
            "icon": "◷",
        },
        {
            "name": "Notes",
            "description": "Create and organize personal notes",
            "app_id": "notes",
            "icon": "▤",
        },
        {
            "name": "Clipboard Manager",
            "description": "View and manage copied text",
            "app_id": "clipboard",
            "icon": "▣",
        },
        {
            "name": "Task Manager",
            "description": "Organize tasks, priorities and due dates",
            "app_id": "tasks",
            "icon": "✓",
        },
        {
            "name": "Network Manager",
            "description": "View network interfaces and traffic information",
            "app_id": "network",
            "icon": "⌁",
        },
        {
            "name": "Calendar and Scheduler",
            "description": "Create and manage scheduled events",
            "app_id": "calendar",
            "icon": "▦",
        },
        {
            "name": "System Cleanup",
            "description": "Scan temporary files and review cleanup candidates",
            "app_id": "cleanup",
            "icon": "✧",
        },
        {
            "name": "Backup Manager",
            "description": "Create ZIP backups of selected folders",
            "app_id": "backup",
            "icon": "▣",
        },
        {
            "name": "Network Monitor",
            "description": "Monitor live upload and download speeds and network interfaces",
            "app_id": "network_monitor",
            "icon": "⌁",
        },
        {
            "name": "Backup History",
            "description": "Review, open and delete existing ZIP backups",
            "app_id": "backup_history",
            "icon": "▣",
        },
        {
            "name": "System Resource Alerts",
            "description": "Monitor CPU, memory and disk thresholds",
            "app_id": "resource_alerts",
            "icon": "⚠",
        },
        {
            "name": "Universal Search",
            "description": "Search applications and files",
            "app_id": "universal_search",
            "icon": "⌕",
        },
    ]

    SETTINGS = [
        {
            "name": "Appearance",
            "description": "Theme, colors and visual appearance",
            "keywords": "appearance theme dark light accent color wallpaper",
        },
        {
            "name": "Desktop",
            "description": "Desktop icons, clock and system status",
            "keywords": "desktop icons clock status widgets",
        },
        {
            "name": "Notifications",
            "description": "Notification preferences and alerts",
            "keywords": "notifications alerts sounds notification center",
        },
        {
            "name": "Startup",
            "description": "Startup application preferences",
            "keywords": "startup launch boot applications",
        },
        {
            "name": "System",
            "description": "General system preferences",
            "keywords": "system general performance preferences",
        },
    ]

    def __init__(self):
        super().__init__()

        self.setObjectName("universalSearch")
        self.setWindowTitle("Novux Search")
        self.setMinimumSize(600, 450)
        self.resize(720, 580)

        self.search_id = 0
        self.pending_query = ""
        self.pending_search_id = 0

        self.workers = []
        self.closing = False

        # Prepare searchable application data once.
        self.application_search_data = [
            (
                app,
                (
                    app["name"] + " "
                    + app["description"] + " "
                    + app["app_id"]
                ).casefold()
            )
            for app in self.APPLICATIONS
        ]

        self.settings_search_data = [
            (
                setting,
                (
                    setting["name"] + " "
                    + setting["description"] + " "
                    + setting["keywords"]
                ).casefold()
            )
            for setting in self.SETTINGS
        ]

        self.search_timer = QTimer(self)
        self.search_timer.setSingleShot(True)
        self.search_timer.timeout.connect(
            self.run_scheduled_search
        )

        self.setup_ui()
        self.setup_connections()
        self.apply_search_style()
        self.show_suggestions()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(22, 22, 22, 22)
        main_layout.setSpacing(13)

        header = QHBoxLayout()
        title_layout = QVBoxLayout()

        self.title_label = QLabel("NOVUX SEARCH")
        self.title_label.setObjectName("searchTitle")

        self.subtitle_label = QLabel(
            "Search applications, files, folders and settings"
        )
        self.subtitle_label.setObjectName("searchSubtitle")

        title_layout.addWidget(self.title_label)
        title_layout.addWidget(self.subtitle_label)

        header.addLayout(title_layout)
        header.addStretch()

        self.close_button = QPushButton("✕")
        self.close_button.setObjectName("searchCloseButton")
        self.close_button.setFixedSize(36, 36)

        header.addWidget(self.close_button)
        main_layout.addLayout(header)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("searchInput")
        self.search_input.setPlaceholderText("Search Novux...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.setMinimumHeight(48)

        main_layout.addWidget(self.search_input)

        filter_row = QHBoxLayout()
        filter_row.addWidget(QLabel("Search in:"))

        self.filter_combo = QComboBox()
        self.filter_combo.addItems([
            "Everything",
            "Applications",
            "Files",
            "Settings",
        ])

        filter_row.addWidget(self.filter_combo)
        filter_row.addStretch()

        main_layout.addLayout(filter_row)

        self.results_label = QLabel("SUGGESTED APPLICATIONS")
        self.results_label.setObjectName("searchSectionTitle")

        main_layout.addWidget(self.results_label)

        self.results_list = QListWidget()
        self.results_list.setObjectName("searchResults")
        self.results_list.setSpacing(5)

        self.results_list.setSelectionMode(
            QListWidget.SelectionMode.SingleSelection
        )

        self.results_list.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        main_layout.addWidget(self.results_list, 1)

        footer = QHBoxLayout()

        self.status_label = QLabel("Start typing to search")
        self.status_label.setObjectName("searchStatus")

        self.shortcut_label = QLabel(
            "ENTER  Open     ESC  Close"
        )
        self.shortcut_label.setObjectName("searchShortcut")

        footer.addWidget(self.status_label)
        footer.addStretch()
        footer.addWidget(self.shortcut_label)

        main_layout.addLayout(footer)

    # ==========================================
    # SEARCH STYLE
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
            }

            QPushButton#searchCloseButton:hover {
                background-color: #263650;
                color: #FFFFFF;
            }

            QLineEdit#searchInput, QComboBox {
                background-color: #111B2E;
                color: #E8EEFF;
                border: 1px solid #29405F;
                border-radius: 9px;
                padding: 10px;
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

            QLabel#searchStatus, QLabel#searchShortcut {
                color: #7F91AD;
                font-size: 10px;
            }
        """)

    # ==========================================
    # SIGNAL CONNECTIONS
    # ==========================================

    def setup_connections(self):
        self.search_input.textChanged.connect(
            self.schedule_search
        )

        self.search_input.returnPressed.connect(
            self.open_first_result
        )

        self.filter_combo.currentTextChanged.connect(
            self.filter_changed
        )

        self.results_list.itemActivated.connect(
            self.open_selected_result
        )

        self.close_button.clicked.connect(self.hide)

    # ==========================================
    # WINDOW EVENTS
    # ==========================================

    def showEvent(self, event):
        super().showEvent(event)

        self.search_input.setFocus()
        self.search_input.selectAll()

        if not self.search_input.text():
            self.show_suggestions()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.hide()
            event.accept()
            return

        super().keyPressEvent(event)

    # ==========================================
    # SEARCH SCHEDULING
    # ==========================================

    def filter_changed(self, *_):
        self.schedule_search(
            self.search_input.text()
        )

    def stop_old_workers(self):
        for worker in self.workers:
            if worker.isRunning():
                worker.requestInterruption()

    def schedule_search(self, text):
        self.search_id += 1
        self.pending_search_id = self.search_id
        self.pending_query = text.strip()

        self.search_timer.stop()

        # Ask previous background searches to stop.
        self.stop_old_workers()

        if not self.pending_query:
            self.show_suggestions()
            return

        self.results_list.clear()
        self.results_label.setText("SEARCH RESULTS")
        self.status_label.setText("Preparing search...")

        self.search_timer.start(350)

    def run_scheduled_search(self):
        if not self.pending_query or self.closing:
            return

        self.perform_search(
            self.pending_query,
            self.pending_search_id
        )

    # ==========================================
    # SEARCH EXECUTION
    # ==========================================

    def perform_search(self, query, search_id):
        if self.closing:
            return

        self.results_list.clear()

        query_lower = query.casefold()
        selected_filter = self.filter_combo.currentText()

        if selected_filter in ("Everything", "Applications"):
            for app, searchable in self.application_search_data:
                if query_lower in searchable:
                    self.add_result(
                        app["icon"],
                        app["name"],
                        app["description"],
                        "Application",
                        app["app_id"]
                    )

        if selected_filter in ("Everything", "Settings"):
            for setting, searchable in self.settings_search_data:
                if query_lower in searchable:
                    self.add_result(
                        "⚙",
                        setting["name"],
                        setting["description"] + " — Open Settings",
                        "Setting",
                        "settings"
                    )

        if selected_filter in ("Everything", "Files"):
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
                "Searching files..."
            )

        else:
            self.finish_search(search_id)

    # ==========================================
    # FILE SEARCH RESULTS
    # ==========================================

    def display_file_results(self, search_id, results):
        if self.closing or search_id != self.search_id:
            return

        for result in results:
            self.add_result(
                "▣" if result["type"] == "Folder" else "▤",
                result["name"],
                result["path"],
                result["type"],
                result["path"]
            )

        self.finish_search(search_id)

    def cleanup_worker(self, worker):
        if worker in self.workers:
            self.workers.remove(worker)

        worker.deleteLater()

    # ==========================================
    # SEARCH COMPLETION
    # ==========================================

    def finish_search(self, search_id):
        if self.closing or search_id != self.search_id:
            return

        count = self.results_list.count()

        if count:
            self.results_list.setCurrentRow(0)
            self.status_label.setText(
                f"{count} result(s) found"
            )
        else:
            self.status_label.setText(
                "No matching results found."
            )

        self.results_label.setText("SEARCH RESULTS")

    # ==========================================
    # RESULT DISPLAY
    # ==========================================

    def add_result(
        self,
        icon,
        name,
        description,
        result_type,
        result_value
    ):
        item = QListWidgetItem(
            f"{icon}   {name}\n       {description}"
        )

        item.setData(
            Qt.ItemDataRole.UserRole,
            result_type
        )

        item.setData(
            Qt.ItemDataRole.UserRole + 1,
            result_value
        )

        self.results_list.addItem(item)

    # ==========================================
    # SUGGESTIONS
    # ==========================================

    def show_suggestions(self):
        self.search_timer.stop()
        self.results_list.clear()

        self.results_label.setText(
            "SUGGESTED APPLICATIONS"
        )

        for app in self.APPLICATIONS[:6]:
            self.add_result(
                app["icon"],
                app["name"],
                app["description"],
                "Application",
                app["app_id"]
            )

        self.status_label.setText(
            "Start typing to search"
        )

    # ==========================================
    # OPEN RESULTS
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

        if result_type in ("Application", "Setting"):
            self.app_selected.emit(result_value)

        elif result_type in ("File", "Folder"):
            self.file_selected.emit(result_value)

    # ==========================================
    # CLEANUP
    # ==========================================

    def closeEvent(self, event):
        self.closing = True
        self.search_timer.stop()

        self.stop_old_workers()

        # Wait for active workers to finish before this
        # widget and its signal receivers are destroyed.
        for worker in self.workers[:]:
            if worker.isRunning():
                worker.wait()

        self.workers.clear()

        super().closeEvent(event)
