import json
from pathlib import Path

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QLineEdit, QComboBox,
    QFrame, QScrollArea, QSizePolicy, QToolButton,
)


class ApplicationLauncher(QWidget):

    app_selected = Signal(str)

    def __init__(self):
        super().__init__()

        self.setObjectName("applicationLauncher")

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )
        self.data_directory.mkdir(parents=True, exist_ok=True)

        self.preferences_file = (
            self.data_directory / "launcher_preferences.json"
        )

        self.favorites = []
        self.recent = []
        self.selected_category = "All Categories"
        self.filtered_applications = []

        self.applications = [
            {
                "name": "Dashboard",
                "description": "Your Novux workspace",
                "icon": "⌂",
                "category": "System",
                "app_id": "home",
            },
            {
                "name": "Application Launcher",
                "description": "Discover and open Novux applications",
                "icon": "▦",
                "category": "System",
                "app_id": "launcher",
            },
            {
                "name": "Universal Search",
                "description": "Search applications, files and settings",
                "icon": "⌕",
                "category": "Utilities",
                "app_id": "universal_search",
            },
            {
                "name": "Quick Settings",
                "description": "Access desktop settings and controls",
                "icon": "☷",
                "category": "Personalization",
                "app_id": "quick_settings",
            },
            {
                "name": "File Manager",
                "description": "Browse and manage files and folders",
                "icon": "▣",
                "category": "Utilities",
                "app_id": "files",
            },
            {
                "name": "Terminal",
                "description": "Execute system commands",
                "icon": "⌘",
                "category": "Utilities",
                "app_id": "terminal",
            },
            {
                "name": "Process Manager",
                "description": "View and manage running processes",
                "icon": "▤",
                "category": "System",
                "app_id": "processes",
            },
            {
                "name": "System Monitor",
                "description": "Monitor CPU, memory, disk and network",
                "icon": "◉",
                "category": "System",
                "app_id": "monitor",
            },
            {
                "name": "Performance History",
                "description": "Track CPU, memory and disk usage over time",
                "icon": "◷",
                "category": "System",
                "app_id": "performance_history",
            },
            {
                "name": "System Information",
                "description": "View hardware and operating system information",
                "icon": "ⓘ",
                "category": "System",
                "app_id": "system_info",
            },
            {
                "name": "Security Center",
                "description": "Review Windows protection and firewall status",
                "icon": "⛨",
                "category": "System",
                "app_id": "security",
            },
            {
                "name": "Storage Analyzer",
                "description": "Analyze drives, folders and large files",
                "icon": "▧",
                "category": "Utilities",
                "app_id": "storage",
            },
            {
                "name": "Startup Manager",
                "description": "Inspect applications that start with Windows",
                "icon": "◷",
                "category": "System",
                "app_id": "startup",
            },
            {
                "name": "Notifications",
                "description": "View desktop notifications",
                "icon": "♧",
                "category": "System",
                "app_id": "notifications",
            },
            {
                "name": "Settings",
                "description": "Configure your Novux desktop environment",
                "icon": "⚙",
                "category": "Personalization",
                "app_id": "settings",
            },
            {
                "name": "Notes",
                "description": "Create, edit and organize personal notes",
                "icon": "▤",
                "category": "Productivity",
                "app_id": "notes",
            },
            {
                "name": "Clipboard Manager",
                "description": "View and manage copied text",
                "icon": "▣",
                "category": "Productivity",
                "app_id": "clipboard",
            },
            {
                "name": "Task Manager",
                "description": "Organize tasks, priorities and due dates",
                "icon": "✓",
                "category": "Productivity",
                "app_id": "tasks",
            },
            {
                "name": "Network Manager",
                "description": "View network interfaces and traffic information",
                "icon": "⌁",
                "category": "System",
                "app_id": "network",
            },
            {
                "name": "Calendar and Scheduler",
                "description": "Create and manage scheduled events",
                "icon": "▦",
                "category": "Productivity",
                "app_id": "calendar",
            },
            {
                "name": "System Cleanup",
                "description": "Scan temporary files and review cleanup candidates",
                "icon": "✧",
                "category": "Utilities",
                "app_id": "cleanup",
            },
            {
                "name": "Backup Manager",
                "description": "Create ZIP backups of selected folders",
                "icon": "▣",
                "category": "Utilities",
                "app_id": "backup",
            },
            {
                "name": "Network Monitor",
                "description": "Monitor live upload and download speeds",
                "icon": "⌁",
                "category": "System",
                "app_id": "network_monitor",
            },
            {
                "name": "Backup History",
                "description": "Review, open and delete existing ZIP backups",
                "icon": "▣",
                "category": "Utilities",
                "app_id": "backup_history",
            },
        ]

        self.load_preferences()
        self.setup_ui()
        self.setup_shortcuts()
        self.populate_applications()

    # ==========================================
    # PREFERENCES
    # ==========================================

    def load_preferences(self):
        if not self.preferences_file.exists():
            return

        try:
            with self.preferences_file.open(
                "r", encoding="utf-8"
            ) as file:
                data = json.load(file)

            if isinstance(data, dict):
                valid_ids = {
                    app["app_id"] for app in self.applications
                }

                saved_favorites = data.get("favorites", [])
                saved_recent = data.get("recent", [])

                if not isinstance(saved_favorites, list):
                    saved_favorites = []

                if not isinstance(saved_recent, list):
                    saved_recent = []

                self.favorites = [
                    item for item in saved_favorites
                    if item in valid_ids
                ]

                self.recent = [
                    item for item in saved_recent
                    if item in valid_ids
                ][:8]

        except (OSError, json.JSONDecodeError):
            self.favorites = []
            self.recent = []

    def save_preferences(self):
        temporary_file = self.preferences_file.with_suffix(".tmp")

        try:
            with temporary_file.open(
                "w", encoding="utf-8"
            ) as file:
                json.dump(
                    {
                        "favorites": self.favorites,
                        "recent": self.recent,
                    },
                    file,
                    indent=4
                )

            temporary_file.replace(self.preferences_file)

        except OSError:
            pass

    # ==========================================
    # KEYBOARD SHORTCUTS
    # ==========================================

    def setup_shortcuts(self):
        self.search_shortcut = QShortcut(
            QKeySequence("Ctrl+F"), self
        )
        self.search_shortcut.activated.connect(
            self.focus_search
        )

        self.clear_shortcut = QShortcut(
            QKeySequence("Escape"), self
        )
        self.clear_shortcut.activated.connect(
            self.clear_search
        )

        self.open_shortcut = QShortcut(
            QKeySequence("Return"), self
        )
        self.open_shortcut.activated.connect(
            self.open_first_result
        )

        self.enter_shortcut = QShortcut(
            QKeySequence("Enter"), self
        )
        self.enter_shortcut.activated.connect(
            self.open_first_result
        )

    def focus_search(self):
        self.search_input.setFocus()
        self.search_input.selectAll()

    def clear_search(self):
        if self.search_input.text():
            self.search_input.clear()
        else:
            self.search_input.clearFocus()

    def open_first_result(self):
        if self.filtered_applications:
            first_app = self.filtered_applications[0]
            self.launch_application(first_app["app_id"])

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(14)

        header = QHBoxLayout()
        header_text = QVBoxLayout()

        title = QLabel("Application Launcher")
        title.setObjectName("launcherTitle")

        subtitle = QLabel(
            "Discover and launch your Novux applications."
        )
        subtitle.setObjectName("launcherSubtitle")

        header_text.addWidget(title)
        header_text.addWidget(subtitle)

        header.addLayout(header_text)
        header.addStretch()

        main_layout.addLayout(header)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("launcherSearch")
        self.search_input.setPlaceholderText(
            "Search applications...  (Ctrl+F)"
        )
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(
            self.populate_applications
        )

        main_layout.addWidget(self.search_input)

        filter_row = QHBoxLayout()

        self.category_combo = QComboBox()
        self.category_combo.addItems([
            "All Categories",
            "System",
            "Utilities",
            "Personalization",
            "Productivity",
        ])
        self.category_combo.currentTextChanged.connect(
            self.category_changed
        )

        self.view_combo = QComboBox()
        self.view_combo.addItems([
            "All Applications",
            "Favorites",
            "Recently Opened",
        ])
        self.view_combo.currentTextChanged.connect(
            self.populate_applications
        )

        filter_row.addWidget(QLabel("Category"))
        filter_row.addWidget(self.category_combo)
        filter_row.addWidget(QLabel("View"))
        filter_row.addWidget(self.view_combo)
        filter_row.addStretch()

        main_layout.addLayout(filter_row)

        self.application_count = QLabel()
        self.application_count.setObjectName("launcherCount")
        main_layout.addWidget(self.application_count)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll_area.setObjectName("launcherScrollArea")

        self.application_container = QWidget()
        self.application_container.setObjectName(
            "launcherContainer"
        )

        self.grid_layout = QGridLayout(
            self.application_container
        )
        self.grid_layout.setContentsMargins(5, 5, 5, 5)
        self.grid_layout.setSpacing(14)

        self.scroll_area.setWidget(
            self.application_container
        )
        main_layout.addWidget(self.scroll_area, 1)

        footer = QLabel(
            "NOVUX  /  APPLICATION CENTER  /  "
            "CTRL+F TO SEARCH  /  ESC TO CLEAR"
        )
        footer.setObjectName("launcherFooter")
        main_layout.addWidget(footer)

    # ==========================================
    # CATEGORY FILTER
    # ==========================================

    def category_changed(self, category):
        self.selected_category = category
        self.populate_applications()

    # ==========================================
    # APPLICATION CARDS
    # ==========================================

    def create_application_card(self, application):
        card = QFrame()
        card.setObjectName("launcherAppCard")
        card.setMinimumHeight(145)

        card.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        layout = QVBoxLayout(card)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(6)

        top_row = QHBoxLayout()

        icon = QLabel(application["icon"])
        icon.setObjectName("launcherAppIcon")

        favorite_button = QToolButton()
        favorite_button.setText(
            "★" if application["app_id"] in self.favorites
            else "☆"
        )
        favorite_button.setToolTip(
            "Add or remove favorite"
        )
        favorite_button.clicked.connect(
            lambda checked=False, key=application["app_id"]:
            self.toggle_favorite(key)
        )

        top_row.addWidget(icon)
        top_row.addStretch()
        top_row.addWidget(favorite_button)

        layout.addLayout(top_row)

        name = QLabel(application["name"])
        name.setObjectName("launcherAppName")

        description = QLabel(application["description"])
        description.setObjectName("launcherAppDescription")
        description.setWordWrap(True)

        category = QLabel(
            application["category"].upper()
        )
        category.setObjectName("launcherAppCategory")

        launch_button = QPushButton("Open Application")
        launch_button.clicked.connect(
            lambda checked=False, key=application["app_id"]:
            self.launch_application(key)
        )

        layout.addWidget(name)
        layout.addWidget(description)
        layout.addStretch()
        layout.addWidget(category)
        layout.addWidget(launch_button)

        return card

    # ==========================================
    # POPULATE APPLICATIONS
    # ==========================================

    def populate_applications(self, *_):
        while self.grid_layout.count():
            item = self.grid_layout.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        search_text = (
            self.search_input.text().strip().lower()
        )

        selected_category = self.category_combo.currentText()
        selected_view = self.view_combo.currentText()

        if selected_view == "Favorites":
            source_ids = self.favorites
        elif selected_view == "Recently Opened":
            source_ids = self.recent
        else:
            source_ids = None

        filtered = []

        for application in self.applications:
            app_id = application["app_id"]

            searchable = (
                application["name"] + " " +
                application["description"] + " " +
                application["category"] + " " +
                application["app_id"]
            ).lower()

            if search_text and search_text not in searchable:
                continue

            if selected_category != "All Categories":
                if application["category"] != selected_category:
                    continue

            if source_ids is not None and app_id not in source_ids:
                continue

            filtered.append(application)

        if selected_view == "Recently Opened":
            filtered.sort(
                key=lambda app: (
                    self.recent.index(app["app_id"])
                    if app["app_id"] in self.recent
                    else 999
                )
            )

        elif selected_view == "Favorites":
            filtered.sort(
                key=lambda app: app["name"].lower()
            )

        else:
            filtered.sort(
                key=lambda app: app["name"].lower()
            )

        self.filtered_applications = filtered

        columns = 3

        for index, application in enumerate(filtered):
            card = self.create_application_card(application)

            self.grid_layout.addWidget(
                card,
                index // columns,
                index % columns
            )

        total = len(self.applications)
        self.application_count.setText(
            f"SHOWING {len(filtered)} OF {total} APPLICATIONS"
        )

        if not filtered:
            empty_label = QLabel(
                "No applications found.\n"
                "Try another search or category."
            )
            empty_label.setObjectName("launcherEmptyMessage")
            empty_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            self.grid_layout.addWidget(
                empty_label, 0, 0, 1, columns
            )

    # ==========================================
    # FAVORITES
    # ==========================================

    def toggle_favorite(self, app_id):
        if app_id in self.favorites:
            self.favorites.remove(app_id)
        else:
            self.favorites.append(app_id)

        self.save_preferences()
        self.populate_applications()

    # ==========================================
    # LAUNCH APPLICATION
    # ==========================================

    def launch_application(self, app_id):
        if app_id in self.recent:
            self.recent.remove(app_id)

        self.recent.insert(0, app_id)
        self.recent = self.recent[:8]

        self.save_preferences()
        self.app_selected.emit(app_id)
