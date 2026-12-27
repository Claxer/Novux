import os

from pathlib import Path

from PySide6.QtCore import (
    Qt,
    QThread,
    QTimer,
    Signal
)

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QComboBox,
    QPushButton
)


class FileSearchWorker(QThread):

    results_ready = Signal(int, list)

    def __init__(
        self,
        search_id,
        query,
        max_scanned=12000,
        max_results=30
    ):
        super().__init__()

        self.search_id = search_id
        self.query = query.casefold().strip()

        self.max_scanned = max_scanned
        self.max_results = max_results

        self.search_directories = [
            Path.home() / "Desktop",
            Path.home() / "Documents",
            Path.home() / "Downloads",
            Path.home() / "Pictures",
            Path.home() / "Videos",
            Path.home() / "Music"
        ]

    # ==========================================
    # FILE SEARCH
    # ==========================================

    def run(self):

        results = []
        scanned = 0

        if not self.query:
            self.results_ready.emit(
                self.search_id,
                results
            )
            return

        for root_directory in self.search_directories:

            if self.isInterruptionRequested():
                break

            if not root_directory.exists():
                continue

            try:
                for root, directories, files in os.walk(
                    root_directory,
                    topdown=True
                ):

                    if self.isInterruptionRequested():
                        break

                    directories[:] = [
                        directory
                        for directory in directories
                        if not directory.startswith(".")
                    ]

                    current_path = Path(root)

                    for directory in directories:

                        if self.isInterruptionRequested():
                            break

                        scanned += 1

                        if self.query in directory.casefold():

                            results.append({
                                "name": directory,
                                "path": str(current_path / directory),
                                "type": "Folder"
                            })

                        if len(results) >= self.max_results:
                            break

                        if scanned >= self.max_scanned:
                            break

                    if (
                        len(results) >= self.max_results
                        or scanned >= self.max_scanned
                        or self.isInterruptionRequested()
                    ):
                        break

                    for filename in files:

                        if self.isInterruptionRequested():
                            break

                        scanned += 1

                        if self.query in filename.casefold():

                            results.append({
                                "name": filename,
                                "path": str(current_path / filename),
                                "type": "File"
                            })

                        if len(results) >= self.max_results:
                            break

                        if scanned >= self.max_scanned:
                            break

                    if (
                        len(results) >= self.max_results
                        or scanned >= self.max_scanned
                        or self.isInterruptionRequested()
                    ):
                        break

            except (OSError, PermissionError):
                continue

            if (
                len(results) >= self.max_results
                or scanned >= self.max_scanned
                or self.isInterruptionRequested()
            ):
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
            "description": "Open the Novux dashboard",
            "app_id": "home",
            "icon": "⌂"
        },
        {
            "name": "Application Launcher",
            "description": "Browse and open applications",
            "app_id": "launcher",
            "icon": "▦"
        },
        {
            "name": "Quick Settings",
            "description": "Access desktop controls",
            "app_id": "quick_settings",
            "icon": "☷"
        },
        {
            "name": "File Manager",
            "description": "Browse files and folders",
            "app_id": "files",
            "icon": "▣"
        },
        {
            "name": "Terminal",
            "description": "Open the Novux terminal",
            "app_id": "terminal",
            "icon": "⌘"
        },
        {
            "name": "Process Manager",
            "description": "View and manage running processes",
            "app_id": "processes",
            "icon": "▤"
        },
        {
            "name": "System Monitor",
            "description": "Monitor system performance",
            "app_id": "monitor",
            "icon": "◉"
        },
        {
            "name": "System Information",
            "description": "View hardware and OS information",
            "app_id": "system_info",
            "icon": "ⓘ"
        },
        {
            "name": "System Diagnostics Center",
            "description": "Run system health checks and review diagnostic results",
            "app_id": "system_diagnostics",
            "icon": "✚"
        },
        {
            "name": "Security Center",
            "description": "Review Windows security information",
            "app_id": "security",
            "icon": "⛨"
        },
        {
            "name": "Settings",
            "description": "Configure Novux",
            "app_id": "settings",
            "icon": "⚙"
        },
        {
            "name": "Notification Center",
            "description": "View desktop notifications",
            "app_id": "notifications",
            "icon": "♧"
        },
        {
            "name": "System Activity Center",
            "description": "Review application activity and system events",
            "app_id": "activity_center",
            "icon": "◷"
        },
        {
            "name": "Storage Analyzer",
            "description": "Analyze storage usage",
            "app_id": "storage",
            "icon": "▧"
        },
        {
            "name": "Startup Manager",
            "description": "Manage startup applications",
            "app_id": "startup",
            "icon": "◷"
        },
        {
            "name": "Notes",
            "description": "Create and manage notes",
            "app_id": "notes",
            "icon": "▤"
        },
        {
            "name": "Clipboard Manager",
            "description": "Review clipboard history",
            "app_id": "clipboard",
            "icon": "▣"
        },
        {
            "name": "Task Manager",
            "description": "Organize tasks and priorities",
            "app_id": "tasks",
            "icon": "✓"
        },
        {
            "name": "Network Manager",
            "description": "View network information",
            "app_id": "network",
            "icon": "⌁"
        },
        {
            "name": "Calendar and Scheduler",
            "description": "Manage scheduled events",
            "app_id": "calendar",
            "icon": "▦"
        },
        {
            "name": "System Cleanup",
            "description": "Review temporary files",
            "app_id": "cleanup",
            "icon": "✧"
        },
        {
            "name": "Backup Manager",
            "description": "Create and manage backups",
            "app_id": "backup",
            "icon": "▣"
        },
        {
            "name": "Network Monitor",
            "description": "Monitor network activity",
            "app_id": "network_monitor",
            "icon": "⌁"
        },
        {
            "name": "Backup History",
            "description": "Review existing backups",
            "app_id": "backup_history",
            "icon": "▣"
        },
        {
            "name": "Performance History",
            "description": "Review recorded performance",
            "app_id": "performance_history",
            "icon": "◷"
        },
        {
            "name": "System Resource Alerts",
            "description": "Review system resource thresholds",
            "app_id": "resource_alerts",
            "icon": "⚠"
        }
    ]

    SETTINGS = [
        {
            "name": "Appearance",
            "description": "Theme and accent color settings",
            "value": "appearance"
        },
        {
            "name": "Desktop",
            "description": "Desktop interface preferences",
            "value": "desktop"
        },
        {
            "name": "Notifications",
            "description": "Notification preferences",
            "value": "notifications"
        },
        {
            "name": "Startup",
            "description": "Startup application preferences",
            "value": "startup"
        },
        {
            "name": "System",
            "description": "General system preferences",
            "value": "system"
        }
    ]

    def __init__(self):
        super().__init__()

        self.setObjectName("universalSearch")
        self.setWindowTitle("Universal Search")
        self.setMinimumSize(600, 450)
        self.resize(720, 580)

        self.search_id = 0
        self.workers = []
        self.closing = False

        self.application_lookup = {
            app["app_id"]: app
            for app in self.APPLICATIONS
        }

        self.searchable_applications = [
            (
                app["name"],
                app["description"],
                app["app_id"],
                app["icon"]
            )
            for app in self.APPLICATIONS
        ]

        self.searchable_settings = [
            (
                setting["name"],
                setting["description"],
                setting["value"]
            )
            for setting in self.SETTINGS
        ]

        self.setup_ui()

        self.search_timer = QTimer(self)
        self.search_timer.setSingleShot(True)
        self.search_timer.setInterval(350)

        self.search_timer.timeout.connect(
            self.perform_search
        )

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(22, 22, 22, 22)
        main_layout.setSpacing(12)

        title = QLabel("Universal Search")
        title.setObjectName("searchTitle")

        subtitle = QLabel(
            "Search applications, files and system settings."
        )
        subtitle.setObjectName("searchSubtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("universalSearchInput")
        self.search_input.setPlaceholderText(
            "Type to search..."
        )
        self.search_input.setClearButtonEnabled(True)

        self.search_input.textChanged.connect(
            self.schedule_search
        )

        self.search_input.returnPressed.connect(
            self.open_first_result
        )

        main_layout.addWidget(self.search_input)

        filter_layout = QHBoxLayout()

        filter_label = QLabel("Search in")

        self.filter_combo = QComboBox()
        self.filter_combo.addItems([
            "Everything",
            "Applications",
            "Files",
            "Settings"
        ])

        self.filter_combo.currentTextChanged.connect(
            self.schedule_search
        )

        filter_layout.addWidget(filter_label)
        filter_layout.addWidget(self.filter_combo)
        filter_layout.addStretch()

        main_layout.addLayout(filter_layout)

        self.result_list = QListWidget()
        self.result_list.setObjectName("universalSearchResults")

        self.result_list.itemActivated.connect(
            self.open_result
        )

        main_layout.addWidget(self.result_list, 1)

        footer_layout = QHBoxLayout()

        self.status_label = QLabel(
            "Start typing to search Novux."
        )
        self.status_label.setObjectName("searchStatus")

        self.close_button = QPushButton("Close")
        self.close_button.clicked.connect(self.hide)

        footer_layout.addWidget(self.status_label)
        footer_layout.addStretch()
        footer_layout.addWidget(self.close_button)

        main_layout.addLayout(footer_layout)

    # ==========================================
    # SHOW AND FOCUS
    # ==========================================

    def showEvent(self, event):

        super().showEvent(event)

        self.closing = False
        self.search_input.setFocus()
        self.search_input.selectAll()

        if not self.search_input.text().strip():
            self.show_suggestions()

    # ==========================================
    # KEYBOARD SHORTCUTS
    # ==========================================

    def keyPressEvent(self, event):

        if event.key() == Qt.Key.Key_Escape:
            self.hide()
            return

        if event.key() == Qt.Key.Key_Down:
            if self.result_list.count():
                self.result_list.setFocus()
                self.result_list.setCurrentRow(0)
                return

        if event.key() == Qt.Key.Key_Return:
            self.open_first_result()
            return

        super().keyPressEvent(event)

    # ==========================================
    # SCHEDULE SEARCH
    # ==========================================

    def schedule_search(self, *_):

        if self.closing:
            return

        self.search_id += 1

        for worker in list(self.workers):
            if worker.isRunning():
                worker.requestInterruption()

        query = self.search_input.text().strip()

        self.search_timer.stop()

        if not query:
            self.show_suggestions()
            return

        self.result_list.clear()

        self.status_label.setText("Searching...")

        self.search_timer.start()

    # ==========================================
    # PERFORM SEARCH
    # ==========================================

    def perform_search(self):

        if self.closing:
            return

        query = self.search_input.text().strip()

        if not query:
            self.show_suggestions()
            return

        current_search_id = self.search_id
        search_filter = self.filter_combo.currentText()

        query_lower = query.casefold()

        result_count = 0

        # Application search

        if search_filter in ("Everything", "Applications"):

            for app in self.APPLICATIONS:

                searchable = " ".join([
                    app["name"],
                    app["description"],
                    app["app_id"]
                ]).casefold()

                if query_lower in searchable:

                    self.add_result(
                        f'{app["icon"]}  {app["name"]}',
                        app["description"],
                        "Application",
                        app["app_id"]
                    )

                    result_count += 1

        # Settings search

        if search_filter in ("Everything", "Settings"):

            for setting in self.SETTINGS:

                searchable = " ".join([
                    setting["name"],
                    setting["description"],
                    setting["value"]
                ]).casefold()

                if query_lower in searchable:

                    self.add_result(
                        f'⚙  {setting["name"]}',
                        setting["description"],
                        "Setting",
                        setting["value"]
                    )

                    result_count += 1

        # File search

        if search_filter in ("Everything", "Files"):

            worker = FileSearchWorker(
                current_search_id,
                query
            )

            self.workers.append(worker)

            worker.results_ready.connect(
                self.display_file_results
            )

            worker.finished.connect(
                lambda current_worker=worker:
                self.cleanup_worker(current_worker)
            )

            worker.start()

            self.status_label.setText(
                "Searching files and folders..."
            )

        else:
            self.finish_search(result_count)

    # ==========================================
    # DISPLAY FILE RESULTS
    # ==========================================

    def display_file_results(self, search_id, results):

        if self.closing:
            return

        if search_id != self.search_id:
            return

        for result in results:

            name = result.get("name", "Unknown")
            path = result.get("path", "")
            result_type = result.get("type", "File")

            icon = "📁" if result_type == "Folder" else "▤"

            self.add_result(
                f"{icon}  {name}",
                path,
                result_type,
                path
            )

        self.finish_search(self.result_list.count())

    # ==========================================
    # CLEAN UP WORKERS
    # ==========================================

    def cleanup_worker(self, worker):

        if worker in self.workers:
            self.workers.remove(worker)

        worker.deleteLater()

    # ==========================================
    # FINISH SEARCH
    # ==========================================

    def finish_search(self, result_count):

        if self.closing:
            return

        self.status_label.setText(
            f"{result_count} results found."
        )

        if self.result_list.count() == 0:

            empty_item = QListWidgetItem(
                "No matching results found."
            )

            empty_item.setFlags(
                Qt.ItemFlag.NoItemFlags
            )

            self.result_list.addItem(empty_item)

    # ==========================================
    # ADD RESULT
    # ==========================================

    def add_result(
        self,
        title,
        description,
        result_type,
        value
    ):

        item = QListWidgetItem(
            f"{title}\n{description}"
        )

        item.setData(
            Qt.ItemDataRole.UserRole,
            result_type
        )

        item.setData(
            Qt.ItemDataRole.UserRole + 1,
            value
        )

        item.setToolTip(description)

        self.result_list.addItem(item)

    # ==========================================
    # SUGGESTIONS
    # ==========================================

    def show_suggestions(self):

        self.result_list.clear()

        suggestions = [
            "home",
            "files",
            "terminal",
            "monitor",
            "system_diagnostics",
            "settings",
            "activity_center"
        ]

        for app_id in suggestions:

            app = self.application_lookup.get(app_id)

            if not app:
                continue

            self.add_result(
                f'{app["icon"]}  {app["name"]}',
                app["description"],
                "Application",
                app["app_id"]
            )

        self.status_label.setText(
            "Suggested applications."
        )

    # ==========================================
    # OPEN FIRST RESULT
    # ==========================================

    def open_first_result(self):

        if self.result_list.count() == 0:
            return

        item = self.result_list.item(0)

        if item is None:
            return

        if item.data(Qt.ItemDataRole.UserRole) is None:
            return

        self.open_result(item)

    # ==========================================
    # OPEN RESULT
    # ==========================================

    def open_result(self, item):

        result_type = item.data(
            Qt.ItemDataRole.UserRole
        )

        value = item.data(
            Qt.ItemDataRole.UserRole + 1
        )

        if not result_type or not value:
            return

        if result_type == "Application":

            self.app_selected.emit(value)
            self.hide()

        elif result_type in ("File", "Folder"):

            self.file_selected.emit(value)
            self.hide()

        elif result_type == "Setting":

            self.app_selected.emit("settings")
            self.hide()

    # ==========================================
    # CLOSE EVENT
    # ==========================================

    def closeEvent(self, event):

        self.closing = True
        self.search_timer.stop()

        for worker in list(self.workers):

            if worker.isRunning():
                worker.requestInterruption()

        for worker in list(self.workers):

            if worker.isRunning():
                worker.wait(1500)

        self.workers.clear()

        super().closeEvent(event)
