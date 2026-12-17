import os
import sys

from datetime import datetime

from PySide6.QtCore import Qt, QTimer, QProcess, QUrl
from PySide6.QtGui import (
    QColor,
    QKeySequence,
    QShortcut,
    QDesktopServices
)

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QMdiArea,
    QMdiSubWindow,
    QApplication,
    QMessageBox
)

from apps.application_launcher import ApplicationLauncher
from apps.universal_search import UniversalSearch
from apps.system_monitor import SystemMonitor
from apps.process_manager import ProcessManager
from apps.file_manager import FileManager
from apps.terminal import Terminal
from apps.settings_manager import SettingsManager
from apps.settings_panel import SettingsPanel
from apps.appearance_manager import AppearanceManager
from apps.notification_manager import NotificationManager
from apps.notification_center import NotificationCenter
from apps.system_information import SystemInformation
from apps.quick_settings import QuickSettings
from apps.power_menu import PowerMenu

from apps.storage_analyzer import StorageAnalyzer
from apps.startup_manager import StartupManager
from apps.performance_history import PerformanceHistory

from apps.notes import NovuxNotes
from apps.clipboard_manager import ClipboardManager
from apps.task_manager import NovuxTaskManager
from apps.security_center import SecurityCenter
from apps.network_manager import NetworkManager
from apps.calendar_scheduler import CalendarScheduler
from apps.system_cleanup import SystemCleanup
from apps.backup_manager import BackupManager
from apps.network_monitor import NetworkMonitor
from apps.backup_history import BackupHistory


class NovuxDesktop(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Novux")
        self.setObjectName("novuxDesktop")
        self.setMinimumSize(900, 600)

        self.settings_manager = SettingsManager()

        self.appearance_manager = AppearanceManager(
            self.settings_manager
        )

        self.notification_manager = NotificationManager(
            self.settings_manager
        )

        self.setup_ui()
        self.setup_search_shortcut()

        self.notification_manager.notifications_changed.connect(
            self.update_notification_indicator
        )

        self.update_notification_indicator()

        self.apply_settings()
        self.start_clock()

        QTimer.singleShot(
            250,
            self.open_startup_application
        )

    # ==========================================
    # MAIN DESKTOP
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            24, 16, 24, 18
        )

        main_layout.setSpacing(14)

        main_layout.addWidget(
            self.create_top_panel()
        )

        workspace_layout = QHBoxLayout()
        workspace_layout.setSpacing(15)

        self.desktop_icons_container = (
            self.create_desktop_icons()
        )

        workspace_layout.addWidget(
            self.desktop_icons_container
        )

        self.workspace = QMdiArea()
        self.workspace.setObjectName("workspace")

        self.workspace.setViewMode(
            QMdiArea.ViewMode.SubWindowView
        )

        self.workspace.setBackground(
            QColor("#0B1020")
        )

        self.workspace.setOption(
            QMdiArea.AreaOption.DontMaximizeSubWindowOnActivation,
            True
        )

        workspace_layout.addWidget(
            self.workspace,
            1
        )

        main_layout.addLayout(
            workspace_layout,
            1
        )

        main_layout.addWidget(
            self.create_dock(),
            alignment=Qt.AlignmentFlag.AlignHCenter
        )

    # ==========================================
    # STARTUP APPLICATION
    # ==========================================

    def open_startup_application(self):

        startup_app = self.settings_manager.get_setting(
            "system",
            "startup_app",
            "dashboard"
        )

        startup_applications = {
            "dashboard": "home",
            "home": "home",
            "launcher": "launcher",
            "monitor": "monitor",
            "files": "files",
            "terminal": "terminal",
            "processes": "processes",
            "system_info": "system_info",
            "quick_settings": "quick_settings",
            "notifications": "notifications",
            "universal_search": "universal_search",
            "storage": "storage",
            "startup": "startup",
            "performance_history": "performance_history",
            "notes": "notes",
            "clipboard": "clipboard",
            "tasks": "tasks",
            "security": "security",
            "network": "network",
            "calendar": "calendar",
            "cleanup": "cleanup",
            "backup": "backup",
            "network_monitor": "network_monitor",
            "backup_history": "backup_history",
        }

        app_id = startup_applications.get(
            startup_app,
            "home"
        )

        self.open_application(app_id)

    # ==========================================
    # UNIVERSAL SEARCH SHORTCUT
    # ==========================================

    def setup_search_shortcut(self):

        self.search_shortcut = QShortcut(
            QKeySequence("Ctrl+Space"),
            self
        )

        self.search_shortcut.setContext(
            Qt.ShortcutContext.ApplicationShortcut
        )

        self.search_shortcut.activated.connect(
            self.open_universal_search
        )

    def open_universal_search(self):

        self.open_application("universal_search")

        for window in self.workspace.subWindowList():

            if window.property("app_id") == "universal_search":

                search_widget = window.widget()

                if hasattr(search_widget, "search_input"):
                    search_widget.search_input.setFocus()
                    search_widget.search_input.selectAll()

                break

    # ==========================================
    # TOP SYSTEM PANEL
    # ==========================================

    def create_top_panel(self):

        panel = QFrame()
        panel.setObjectName("topPanel")
        panel.setFixedHeight(58)

        layout = QHBoxLayout(panel)

        layout.setContentsMargins(
            20, 0, 20, 0
        )

        layout.setSpacing(15)

        logo = QLabel("✦  NOVUX")
        logo.setObjectName("logo")

        self.launcher_button = QPushButton("▦  Apps")
        self.launcher_button.setObjectName("launcherButton")
        self.launcher_button.setToolTip(
            "Open Application Launcher"
        )
        self.launcher_button.clicked.connect(
            lambda: self.open_application("launcher")
        )

        self.quick_settings_button = QPushButton(
            "⚙  Quick Settings"
        )
        self.quick_settings_button.setObjectName(
            "quickSettingsButton"
        )
        self.quick_settings_button.setToolTip(
            "Open Quick Settings"
        )
        self.quick_settings_button.clicked.connect(
            lambda: self.open_application("quick_settings")
        )

        self.power_button = QPushButton("⏻  Power")
        self.power_button.setObjectName("powerButton")
        self.power_button.setToolTip(
            "Open Novux Power Menu"
        )
        self.power_button.clicked.connect(
            self.open_power_menu
        )

        self.system_status_label = QLabel(
            "● SYSTEM ONLINE"
        )
        self.system_status_label.setObjectName(
            "systemStatus"
        )

        layout.addWidget(logo)
        layout.addWidget(self.launcher_button)
        layout.addWidget(self.quick_settings_button)
        layout.addWidget(self.power_button)
        layout.addSpacing(10)
        layout.addWidget(self.system_status_label)

        layout.addStretch()

        self.cpu_status_label = QLabel(
            "CPU  •  MONITORING"
        )
        self.cpu_status_label.setObjectName("statusLabel")

        self.ram_status_label = QLabel(
            "MEMORY  •  MONITORING"
        )
        self.ram_status_label.setObjectName("statusLabel")

        self.notification_button = QPushButton(
            "🔔  Notifications"
        )
        self.notification_button.setObjectName(
            "notificationButton"
        )
        self.notification_button.setToolTip(
            "Open Notification Center"
        )
        self.notification_button.clicked.connect(
            lambda: self.open_application("notifications")
        )

        self.clock_label = QLabel()
        self.clock_label.setObjectName("clockLabel")

        layout.addWidget(self.cpu_status_label)
        layout.addWidget(self.ram_status_label)
        layout.addWidget(self.notification_button)
        layout.addSpacing(10)
        layout.addWidget(self.clock_label)

        return panel

    # ==========================================
    # DESKTOP SHORTCUTS
    # ==========================================

    def create_desktop_icons(self):

        container = QWidget()
        container.setObjectName("desktopIcons")
        container.setFixedWidth(105)

        layout = QVBoxLayout(container)

        layout.setContentsMargins(
            0, 10, 0, 10
        )

        layout.setSpacing(7)

        applications = [
            ("▣", "My Files", "files"),
            ("⌘", "Terminal", "terminal"),
            ("▤", "Processes", "processes"),
            ("◉", "System Monitor", "monitor"),
            ("◷", "Performance", "performance_history"),
            ("ⓘ", "System Info", "system_info"),
            ("⛨", "Security", "security"),
            ("⚙", "Settings", "settings"),
            ("⌕", "Search", "universal_search"),
            ("▣", "Storage", "storage"),
            ("◷", "Startup", "startup"),
            ("▤", "Notes", "notes"),
            ("▣", "Clipboard", "clipboard"),
            ("✓", "Tasks", "tasks"),
            ("⌁", "Network", "network"),
            ("▦", "Calendar", "calendar"),
            ("✧", "Cleanup", "cleanup"),
            ("▣", "Backup", "backup"),
        ]

        for icon, name, app_id in applications:

            button = QPushButton(
                f"{icon}\n{name}"
            )

            button.setObjectName("desktopIcon")
            button.setFixedSize(100, 62)

            button.clicked.connect(
                lambda checked=False, key=app_id:
                self.open_application(key)
            )

            layout.addWidget(button)

        layout.addStretch()

        return container

    # ==========================================
    # APPLICATION DOCK
    # ==========================================

    def create_dock(self):

        dock = QFrame()
        dock.setObjectName("dock")
        dock.setFixedHeight(82)

        layout = QHBoxLayout(dock)

        layout.setContentsMargins(
            15, 10, 15, 10
        )

        layout.setSpacing(10)

        applications = [
            ("▦", "Apps", "launcher"),
            ("⌂", "Home", "home"),
            ("▣", "Files", "files"),
            ("⌘", "Terminal", "terminal"),
            ("▤", "Processes", "processes"),
            ("◉", "Monitor", "monitor"),
            ("◷", "Performance History", "performance_history"),
            ("ⓘ", "System Info", "system_info"),
            ("⛨", "Security", "security"),
            ("⚙", "Quick Settings", "quick_settings"),
            ("🔔", "Notifications", "notifications"),
            ("⚙", "Settings", "settings"),
            ("⌕", "Search", "universal_search"),
            ("▣", "Storage", "storage"),
            ("◷", "Startup", "startup"),
            ("▤", "Notes", "notes"),
            ("▣", "Clipboard", "clipboard"),
            ("✓", "Tasks", "tasks"),
        ]

        for icon, name, app_id in applications:

            button = QPushButton(icon)
            button.setObjectName("dockButton")
            button.setToolTip(name)
            button.setFixedSize(54, 54)

            button.clicked.connect(
                lambda checked=False, key=app_id:
                self.open_application(key)
            )

            layout.addWidget(button)

        return dock

    # ==========================================
    # DASHBOARD CONTENT
    # ==========================================

    def create_application_content(self, app_id):

        applications = {
            "home": {
                "title": "Novux Dashboard",
                "description": (
                    "Welcome to your Novux desktop environment."
                ),
                "features": [
                    "Desktop Environment",
                    "Application Management",
                    "System Utilities",
                    "Personalized Workspace",
                    "Notification Center",
                    "System Information",
                    "Security Center",
                    "Application Launcher",
                    "Quick Settings",
                    "Universal Search",
                    "Storage Analyzer",
                    "Startup Manager",
                    "Performance History",
                    "Novux Notes",
                    "Clipboard Manager",
                    "Novux Task Manager",
                    "Network Manager",
                    "Calendar and Scheduler",
                    "System Cleanup",
                    "Backup Manager",
                    "Network Monitor",
                    "Backup History",
                ],
            },
        }

        data = applications.get(app_id)

        if data is None:
            return QWidget()

        content = QWidget()
        content.setObjectName("appWindowContent")

        layout = QVBoxLayout(content)

        layout.setContentsMargins(
            25, 25, 25, 25
        )

        layout.setSpacing(15)

        title = QLabel(data["title"])
        title.setObjectName("appTitle")

        description = QLabel(data["description"])
        description.setObjectName("appDescription")
        description.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(description)

        separator = QFrame()
        separator.setObjectName("appSeparator")
        separator.setFixedHeight(1)

        layout.addWidget(separator)

        features_title = QLabel("AVAILABLE MODULES")
        features_title.setObjectName("sectionTitle")
        layout.addWidget(features_title)

        for feature in data["features"]:

            feature_label = QLabel(
                f"  •  {feature}"
            )

            feature_label.setObjectName("featureLabel")
            layout.addWidget(feature_label)

        layout.addStretch()

        status = QLabel("NOVUX  /  MODULE INITIALIZED")
        status.setObjectName("appStatus")
        layout.addWidget(status)

        return content

    # ==========================================
    # APPLICATION LAUNCHER INTEGRATION
    # ==========================================

    def launch_from_launcher(self, app_id):

        launcher = self.sender()

        for window in self.workspace.subWindowList():

            if window.widget() is launcher:
                window.close()
                break

        self.open_application(app_id)

    # ==========================================
    # UNIVERSAL SEARCH INTEGRATION
    # ==========================================

    def launch_from_search(self, app_id):

        search_widget = self.sender()

        for window in self.workspace.subWindowList():

            if window.widget() is search_widget:
                window.close()
                break

        self.open_application(app_id)

    def open_searched_path(self, path):

        search_widget = self.sender()

        for window in self.workspace.subWindowList():

            if window.widget() is search_widget:
                window.close()
                break

        if not os.path.exists(path):

            QMessageBox.warning(
                self,
                "Search Result",
                "The selected file or folder no longer exists."
            )

            return

        opened = QDesktopServices.openUrl(
            QUrl.fromLocalFile(path)
        )

        if not opened:

            QMessageBox.warning(
                self,
                "Unable to Open",
                "Windows could not open the selected item."
            )

    # ==========================================
    # APPLICATION WINDOW MANAGEMENT
    # ==========================================

    def open_application(self, app_id):

        for window in self.workspace.subWindowList():

            if window.property("app_id") == app_id:

                if window.isMinimized():
                    window.showNormal()

                window.show()
                window.raise_()
                window.activateWindow()

                self.workspace.setActiveSubWindow(window)
                return

        applications = {
            "home": "Novux Dashboard",
            "launcher": "Application Launcher",
            "universal_search": "Novux Search",
            "quick_settings": "Quick Settings",
            "files": "File Manager",
            "terminal": "Novux Terminal",
            "processes": "Process Manager",
            "monitor": "System Monitor",
            "performance_history": "Performance History",
            "system_info": "System Information",
            "security": "Security Center",
            "settings": "System Settings",
            "notifications": "Notification Center",
            "storage": "Storage Analyzer",
            "startup": "Startup Manager",
            "notes": "Novux Notes",
            "clipboard": "Clipboard Manager",
            "tasks": "Novux Task Manager",
            "network": "Network Manager",
            "calendar": "Calendar and Scheduler",
            "cleanup": "System Cleanup",
            "backup": "Backup Manager",
            "network_monitor": "Network Monitor",
            "backup_history": "Backup History",
        }

        title = applications.get(app_id)

        if title is None:
            return

        window = QMdiSubWindow()
        window.setObjectName("applicationWindow")
        window.setProperty("app_id", app_id)
        window.setWindowTitle(title)

        if app_id == "launcher":

            content = ApplicationLauncher()
            content.app_selected.connect(
                self.launch_from_launcher
            )

        elif app_id == "universal_search":

            content = UniversalSearch()

            content.app_selected.connect(
                self.launch_from_search
            )

            content.file_selected.connect(
                self.open_searched_path
            )

        elif app_id == "quick_settings":

            content = QuickSettings(self.settings_manager)

            content.settings_changed.connect(
                self.apply_settings
            )

        elif app_id == "files":
            content = FileManager()

        elif app_id == "terminal":
            content = Terminal()

        elif app_id == "processes":
            content = ProcessManager()

        elif app_id == "monitor":
            content = SystemMonitor()

        elif app_id == "performance_history":
            content = PerformanceHistory()

        elif app_id == "system_info":
            content = SystemInformation()

        elif app_id == "security":
            content = SecurityCenter(
                self.notification_manager
            )

        elif app_id == "settings":

            content = SettingsPanel(self.settings_manager)

            self.connect_settings_controls(content)

        elif app_id == "notifications":

            content = NotificationCenter(
                self.notification_manager
            )

        elif app_id == "storage":
            content = StorageAnalyzer()

        elif app_id == "startup":
            content = StartupManager()

        elif app_id == "notes":
            content = NovuxNotes()

        elif app_id == "clipboard":
            content = ClipboardManager()

        elif app_id == "tasks":
            content = NovuxTaskManager()

        elif app_id == "network":
            content = NetworkManager()

        elif app_id == "calendar":
            content = CalendarScheduler()

        elif app_id == "cleanup":
            content = SystemCleanup()

        elif app_id == "backup":
            content = BackupManager()

        elif app_id == "network_monitor":
            content = NetworkMonitor()

        elif app_id == "backup_history":
            content = BackupHistory()

        else:
            content = self.create_application_content(app_id)

        window.setWidget(content)

        if app_id in (
            "files",
            "terminal",
            "processes",
            "monitor",
            "performance_history",
            "system_info",
            "security",
            "settings",
            "notifications",
            "launcher",
            "quick_settings",
            "universal_search",
            "storage",
            "startup",
            "notes",
            "clipboard",
            "tasks",
            "network",
            "calendar",
            "cleanup",
            "backup",
            "network_monitor",
            "backup_history",
        ):

            window.setMinimumSize(600, 420)
            window.resize(950, 650)

        else:

            window.setMinimumSize(360, 260)
            window.resize(520, 380)

        window.setAttribute(
            Qt.WidgetAttribute.WA_DeleteOnClose,
            True
        )

        self.workspace.addSubWindow(window)

        open_count = len(
            self.workspace.subWindowList()
        )

        offset = (open_count - 1) * 30

        window.move(
            35 + offset,
            35 + offset
        )

        window.show()
        window.raise_()
        window.activateWindow()

        self.workspace.setActiveSubWindow(window)

    # ==========================================
    # POWER MENU INTEGRATION
    # ==========================================

    def open_power_menu(self):

        self.power_menu = PowerMenu(self)

        self.power_menu.action_requested.connect(
            self.handle_power_action
        )

        self.power_menu.exec()

    def handle_power_action(self, action):

        if action == "lock":

            QMessageBox.information(
                self,
                "Novux Lock Screen",
                "Novux session locked.\n\n"
                "This is currently a simulated lock screen."
            )

        elif action == "sleep":

            QMessageBox.information(
                self,
                "Novux Sleep Mode",
                "Novux has entered simulated sleep mode."
            )

        elif action == "restart":
            self.restart_novux()

        elif action == "shutdown":
            self.shutdown_novux()

    # ==========================================
    # RESTART NOVUX
    # ==========================================

    def restart_novux(self):

        confirmation = QMessageBox.question(
            self,
            "Restart Novux",
            "Are you sure you want to restart Novux?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        script_path = os.path.abspath(sys.argv[0])

        arguments = [
            script_path,
            *sys.argv[1:]
        ]

        result = QProcess.startDetached(
            sys.executable,
            arguments,
            os.getcwd()
        )

        if isinstance(result, tuple):
            started = result[0]
        else:
            started = result

        if started:
            QApplication.quit()
        else:
            QMessageBox.warning(
                self,
                "Restart Failed",
                "Novux could not restart automatically."
            )

    # ==========================================
    # SHUT DOWN NOVUX
    # ==========================================

    def shutdown_novux(self):

        confirmation = QMessageBox.question(
            self,
            "Shut Down Novux",
            "Are you sure you want to close Novux?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation == QMessageBox.StandardButton.Yes:
            QApplication.quit()

    # ==========================================
    # NOTIFICATION INTEGRATION
    # ==========================================

    def update_notification_indicator(self):

        unread_count = (
            self.notification_manager.get_unread_count()
        )

        if unread_count > 0:
            self.notification_button.setText(
                f"🔔  Notifications ({unread_count})"
            )
        else:
            self.notification_button.setText(
                "🔔  Notifications"
            )

        self.notification_button.setToolTip(
            f"{unread_count} unread notifications"
        )

    # ==========================================
    # SETTINGS INTEGRATION
    # ==========================================

    def connect_settings_controls(self, settings_panel):

        settings_panel.settings_changed.connect(
            self.apply_settings
        )

    def apply_settings(self, *args):

        self.appearance_manager.apply(
            self,
            self.workspace
        )

        show_icons = self.settings_manager.get_setting(
            "desktop",
            "show_desktop_icons",
            True
        )

        self.desktop_icons_container.setVisible(
            show_icons
        )

        show_clock = self.settings_manager.get_setting(
            "desktop",
            "show_clock",
            True
        )

        self.clock_label.setVisible(show_clock)

        show_status = self.settings_manager.get_setting(
            "desktop",
            "show_system_status",
            True
        )

        self.system_status_label.setVisible(show_status)
        self.cpu_status_label.setVisible(show_status)
        self.ram_status_label.setVisible(show_status)

        notifications_enabled = self.settings_manager.get_setting(
            "system",
            "notifications_enabled",
            True
        )

        self.notification_button.setVisible(
            notifications_enabled
        )

    # ==========================================
    # LIVE CLOCK
    # ==========================================

    def start_clock(self):

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)

        self.update_clock()

    def update_clock(self):

        now = datetime.now()

        self.clock_label.setText(
            now.strftime("%I:%M %p  |  %b %d, %Y")
        )
