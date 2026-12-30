import os
import sys
import shiboken6

from datetime import datetime

try:
    import psutil
except ImportError:
    psutil = None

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
    QGridLayout,
    QLabel,
    QPushButton,
    QFrame,
    QProgressBar,
    QMdiArea,
    QMdiSubWindow,
    QApplication,
    QMessageBox
)

# APPLICATIONS

from apps.application_launcher import ApplicationLauncher
from apps.app_center import AppCenter
from apps.universal_search import UniversalSearch
from apps.system_monitor import SystemMonitor
from apps.process_manager import ProcessManager
from apps.file_manager import FileManager
from apps.terminal import Terminal

# SETTINGS

from apps.settings_manager import SettingsManager
from apps.settings_panel import SettingsPanel
from apps.appearance_manager import AppearanceManager

# NOTIFICATIONS

from apps.notification_manager import NotificationManager
from apps.notification_center import NotificationCenter

# SYSTEM TOOLS

from apps.system_information import SystemInformation
from apps.quick_settings import QuickSettings
from apps.power_menu import PowerMenu

from apps.storage_analyzer import StorageAnalyzer
from apps.startup_manager import StartupManager
from apps.performance_history import PerformanceHistory
from apps.resource_alerts import ResourceAlerts
from apps.system_diagnostics import SystemDiagnostics

# PRODUCTIVITY

from apps.notes import NovuxNotes
from apps.clipboard_manager import ClipboardManager
from apps.task_manager import NovuxTaskManager

# ADDITIONAL APPLICATIONS

from apps.security_center import SecurityCenter
from apps.network_manager import NetworkManager
from apps.calendar_scheduler import CalendarScheduler
from apps.system_cleanup import SystemCleanup
from apps.backup_manager import BackupManager
from apps.network_monitor import NetworkMonitor
from apps.backup_history import BackupHistory

# ACTIVITY CENTER

from apps.activity_manager import ActivityManager
from apps.activity_center import ActivityCenter

# CORE

from core.java_engine_manager import JavaEngineManager
from core.window_snap_manager import WindowSnapManager


# ==========================================
# NOVUX APPLICATION WINDOW
# ==========================================

class NovuxApplicationWindow(QMdiSubWindow):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.on_close_callback = None

    def closeEvent(self, event):

        callback = self.on_close_callback
        self.on_close_callback = None

        if callback:
            callback()

        super().closeEvent(event)


class NovuxDesktop(QWidget):

    def __init__(self):
        super().__init__()

        self._shutting_down = False

        self.setWindowTitle("Novux")
        self.setObjectName("novuxDesktop")
        self.setMinimumSize(900, 600)

        # ==========================================
        # SYSTEM MANAGERS
        # ==========================================

        self.settings_manager = SettingsManager()

        self.appearance_manager = AppearanceManager(
            self.settings_manager
        )

        self.notification_manager = NotificationManager(
            self.settings_manager
        )

        self.activity_manager = ActivityManager()

        self.notification_manager.notification_added.connect(
            self.activity_manager.record_notification
        )

        # ==========================================
        # JAVA ENGINE
        # ==========================================

        self.java_engine = JavaEngineManager(self)

        # ==========================================
        # INITIALIZE DESKTOP
        # ==========================================

        self.setup_ui()
        self.setup_search_shortcut()
        self.setup_window_snap_shortcuts()

        self.notification_manager.notifications_changed.connect(
            self.update_notification_indicator
        )

        # JAVA ENGINE SIGNALS

        self.java_engine.engine_started.connect(
            self.handle_java_engine_started
        )

        self.java_engine.engine_stopped.connect(
            self.handle_java_engine_stopped
        )

        self.java_engine.response_received.connect(
            self.handle_java_engine_response
        )

        self.java_engine.error_occurred.connect(
            self.handle_java_engine_error
        )

        # JAVA ENGINE HEALTH MONITOR

        self.java_health_timer = QTimer(self)

        self.java_health_timer.timeout.connect(
            self.check_java_engine_health
        )

        self.update_notification_indicator()
        self.apply_settings()
        self.start_clock()

        # START JAVA ENGINE

        QTimer.singleShot(
            100,
            self.start_java_engine
        )

        # OPEN STARTUP APPLICATION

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

        self.window_snap_manager = WindowSnapManager(
            self.workspace
        )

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
            "app_center": "app_center",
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
            "resource_alerts": "resource_alerts",
            "system_diagnostics": "system_diagnostics",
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
            "activity_center": "activity_center",
        }

        self.open_application(
            startup_applications.get(
                startup_app,
                "home"
            )
        )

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

    # ==========================================
    # WINDOW SNAP SHORTCUTS
    # ==========================================

    def setup_window_snap_shortcuts(self):

        shortcuts = {
            "Ctrl+Alt+Left": "left",
            "Ctrl+Alt+Right": "right",
            "Ctrl+Alt+1": "top_left",
            "Ctrl+Alt+2": "top_right",
            "Ctrl+Alt+3": "bottom_left",
            "Ctrl+Alt+4": "bottom_right",
            "Ctrl+Alt+Up": "maximize"
        }

        self.window_snap_shortcuts = []

        for key, position in shortcuts.items():

            shortcut = QShortcut(
                QKeySequence(key),
                self
            )

            shortcut.setContext(
                Qt.ShortcutContext.ApplicationShortcut
            )

            shortcut.activated.connect(
                lambda pos=position:
                self.snap_active_window(pos)
            )

            self.window_snap_shortcuts.append(
                shortcut
            )

        restore_shortcut = QShortcut(
            QKeySequence("Ctrl+Alt+Down"),
            self
        )

        restore_shortcut.setContext(
            Qt.ShortcutContext.ApplicationShortcut
        )

        restore_shortcut.activated.connect(
            self.restore_active_window
        )

        self.window_snap_shortcuts.append(
            restore_shortcut
        )

    def snap_active_window(self, position):

        window = self.workspace.activeSubWindow()

        if window is None:
            return

        self.window_snap_manager.snap_window(
            window,
            position
        )

    def restore_active_window(self):

        window = self.workspace.activeSubWindow()

        if window is None:
            return

        self.window_snap_manager.restore_window(
            window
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

        # APPLICATION LAUNCHER

        self.launcher_button = QPushButton("▦  Apps")
        self.launcher_button.setObjectName("launcherButton")

        self.launcher_button.setToolTip(
            "Open Application Launcher"
        )

        self.launcher_button.clicked.connect(
            lambda: self.open_application("launcher")
        )

        # QUICK SETTINGS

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

        # POWER MENU

        self.power_button = QPushButton("⏻  Power")
        self.power_button.setObjectName("powerButton")

        self.power_button.setToolTip(
            "Open Novux Power Menu"
        )

        self.power_button.clicked.connect(
            self.open_power_menu
        )

        # SYSTEM STATUS

        self.system_status_label = QLabel(
            "● SYSTEM ONLINE"
        )

        self.system_status_label.setObjectName(
            "systemStatus"
        )

        # JAVA ENGINE STATUS

        self.java_engine_status_label = QLabel(
            "JAVA ENGINE • STARTING"
        )

        self.java_engine_status_label.setObjectName(
            "statusLabel"
        )

        self.java_engine_status_label.setToolTip(
            "Novux Java Engine Status"
        )

        layout.addWidget(logo)
        layout.addWidget(self.launcher_button)
        layout.addWidget(self.quick_settings_button)
        layout.addWidget(self.power_button)
        layout.addSpacing(10)
        layout.addWidget(self.system_status_label)
        layout.addWidget(self.java_engine_status_label)
        layout.addStretch()

        # CPU STATUS

        self.cpu_status_label = QLabel(
            "CPU  •  MONITORING"
        )

        self.cpu_status_label.setObjectName(
            "statusLabel"
        )

        # MEMORY STATUS

        self.ram_status_label = QLabel(
            "MEMORY  •  MONITORING"
        )

        self.ram_status_label.setObjectName(
            "statusLabel"
        )

        # NOTIFICATIONS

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

        # CLOCK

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
            ("⚠", "Resource Alerts", "resource_alerts"),
            ("✚", "Diagnostics", "system_diagnostics"),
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
            ("◷", "Activity Center", "activity_center"),
            ("▤", "App Center", "app_center"),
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
            ("▤", "App Center", "app_center"),
            ("⌂", "Home", "home"),
            ("▣", "Files", "files"),
            ("⌘", "Terminal", "terminal"),
            ("▤", "Processes", "processes"),
            ("◉", "Monitor", "monitor"),
            ("◷", "Performance History", "performance_history"),
            ("⚠", "Resource Alerts", "resource_alerts"),
            ("✚", "Diagnostics", "system_diagnostics"),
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
            ("◷", "Activity Center", "activity_center"),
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
    # DASHBOARD
    # ==========================================

    def create_application_content(self, app_id):

        if app_id != "home":
            return QWidget()

        content = QWidget()
        content.setObjectName("appWindowContent")

        layout = QVBoxLayout(content)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)

        title = QLabel("Welcome to Novux")
        title.setObjectName("appTitle")

        description = QLabel(
            "Your personal desktop environment and system workspace."
        )
        description.setObjectName("appDescription")
        description.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(description)

        # SYSTEM OVERVIEW

        section_title = QLabel("SYSTEM OVERVIEW")
        section_title.setObjectName("sectionTitle")
        layout.addWidget(section_title)

        stats_grid = QGridLayout()
        stats_grid.setSpacing(12)

        self.dashboard_cpu = self.create_dashboard_card(
            "CPU USAGE",
            "Loading..."
        )
        self.dashboard_memory = self.create_dashboard_card(
            "MEMORY USAGE",
            "Loading..."
        )
        self.dashboard_disk = self.create_dashboard_card(
            "SYSTEM DRIVE",
            "Loading..."
        )

        stats_grid.addWidget(self.dashboard_cpu, 0, 0)
        stats_grid.addWidget(self.dashboard_memory, 0, 1)
        stats_grid.addWidget(self.dashboard_disk, 0, 2)

        layout.addLayout(stats_grid)

        if psutil is None:
            warning = QLabel(
                "Install psutil to display live system usage and uptime."
            )
            warning.setObjectName("appDescription")
            layout.addWidget(warning)

        # SYSTEM STATUS

        status_card = QFrame()
        status_card.setObjectName("launcherAppCard")

        status_layout = QVBoxLayout(status_card)
        status_layout.setContentsMargins(14, 12, 14, 12)
        status_layout.setSpacing(6)

        status_title = QLabel("SYSTEM STATUS")
        status_title.setObjectName("sectionTitle")

        self.dashboard_uptime = QLabel("Uptime: Unavailable")
        self.dashboard_uptime.setObjectName("appDescription")

        status_layout.addWidget(status_title)
        status_layout.addWidget(self.dashboard_uptime)

        layout.addWidget(status_card)

        # QUICK ACCESS

        quick_title = QLabel("QUICK ACCESS")
        quick_title.setObjectName("sectionTitle")
        layout.addWidget(quick_title)

        quick_grid = QGridLayout()
        quick_grid.setSpacing(10)

        shortcuts = [
            ("System Monitor", "monitor"),
            ("Performance History", "performance_history"),
            ("Resource Alerts", "resource_alerts"),
            ("System Diagnostics", "system_diagnostics"),
            ("Process Manager", "processes"),
            ("Security Center", "security"),
            ("File Manager", "files"),
            ("System Settings", "settings"),
            ("Network Monitor", "network_monitor"),
            ("Application Launcher", "launcher"),
            ("Activity Center", "activity_center"),
            ("Novux App Center", "app_center"),
        ]

        for index, (name, target) in enumerate(shortcuts):
            button = QPushButton(name)
            button.setMinimumHeight(42)

            button.clicked.connect(
                lambda checked=False, app=target:
                self.open_application(app)
            )

            quick_grid.addWidget(
                button,
                index // 4,
                index % 4
            )

        layout.addLayout(quick_grid)

        # RECENT ACTIVITY

        activity_title = QLabel("RECENT ACTIVITY")
        activity_title.setObjectName("sectionTitle")
        layout.addWidget(activity_title)

        activity_card = QFrame()
        activity_card.setObjectName("launcherAppCard")

        activity_card_layout = QVBoxLayout(activity_card)
        activity_card_layout.setContentsMargins(14, 12, 14, 12)
        activity_card_layout.setSpacing(6)

        self.dashboard_activity = QVBoxLayout()
        self.dashboard_activity.setSpacing(6)

        activity_card_layout.addLayout(self.dashboard_activity)
        layout.addWidget(activity_card)

        self.refresh_dashboard_activity()

        info = QLabel(
            "NOVUX  /  YOUR WORKSPACE  /  SYSTEM ONLINE"
        )
        info.setObjectName("appStatus")

        layout.addStretch()
        layout.addWidget(info)

        # AUTOMATIC DASHBOARD UPDATES

        self.dashboard_timer = QTimer(content)
        self.dashboard_timer.timeout.connect(
            self.update_dashboard_stats
        )
        self.dashboard_timer.timeout.connect(
            self.refresh_dashboard_activity
        )
        self.dashboard_timer.start(2000)

        self.update_dashboard_stats()

        return content

    def create_dashboard_card(self, heading, initial_value):

        card = QFrame()
        card.setObjectName("launcherAppCard")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(14, 12, 14, 12)
        card_layout.setSpacing(8)

        heading_label = QLabel(heading)
        heading_label.setObjectName("sectionTitle")

        value_label = QLabel(initial_value)
        value_label.setObjectName("appTitle")

        progress_bar = QProgressBar()
        progress_bar.setRange(0, 100)
        progress_bar.setValue(0)
        progress_bar.setTextVisible(False)
        progress_bar.setFixedHeight(8)

        card_layout.addWidget(heading_label)
        card_layout.addWidget(value_label)
        card_layout.addWidget(progress_bar)
        card_layout.addStretch()

        card.value_label = value_label
        card.progress_bar = progress_bar

        return card

    def update_dashboard_stats(self):

        if psutil is None:
            return

        try:
            cpu = psutil.cpu_percent(interval=None)
            memory = psutil.virtual_memory().percent

            disk_path = os.path.abspath(os.sep)
            disk = psutil.disk_usage(disk_path).percent

            self.dashboard_cpu.value_label.setText(
                f"{cpu:.1f}%"
            )
            self.dashboard_memory.value_label.setText(
                f"{memory:.1f}%"
            )
            self.dashboard_disk.value_label.setText(
                f"{disk:.1f}%"
            )

            self.dashboard_cpu.progress_bar.setValue(
                max(0, min(100, round(cpu)))
            )
            self.dashboard_memory.progress_bar.setValue(
                max(0, min(100, round(memory)))
            )
            self.dashboard_disk.progress_bar.setValue(
                max(0, min(100, round(disk)))
            )

            boot_time = psutil.boot_time()
            uptime_seconds = max(
                0,
                int(datetime.now().timestamp() - boot_time)
            )

            days, remainder = divmod(uptime_seconds, 86400)
            hours, remainder = divmod(remainder, 3600)
            minutes, _ = divmod(remainder, 60)

            self.dashboard_uptime.setText(
                f"Uptime: {days} days, {hours} hours, {minutes} minutes"
            )

        except (OSError, RuntimeError, ValueError, AttributeError):
            self.dashboard_cpu.value_label.setText("Unavailable")
            self.dashboard_memory.value_label.setText("Unavailable")
            self.dashboard_disk.value_label.setText("Unavailable")
            self.dashboard_uptime.setText("Uptime: Unavailable")

    def refresh_dashboard_activity(self):

        if not hasattr(self, "dashboard_activity"):
            return

        while self.dashboard_activity.count():
            item = self.dashboard_activity.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        activities = self.activity_manager.get_latest_activities(5)

        if not activities:
            empty_label = QLabel("No recent activity yet.")
            empty_label.setObjectName("appDescription")
            self.dashboard_activity.addWidget(empty_label)
            return

        for activity in activities:
            row = QFrame()
            row_layout = QVBoxLayout(row)
            row_layout.setContentsMargins(4, 4, 4, 4)
            row_layout.setSpacing(3)

            activity_title = QLabel(
                str(activity.get("title", "Activity"))
            )
            activity_title.setObjectName("appTitle")

            activity_description = QLabel(
                str(activity.get("description", ""))
            )
            activity_description.setObjectName("appDescription")
            activity_description.setWordWrap(True)

            activity_timestamp = QLabel(
                str(
                    activity.get(
                        "timestamp",
                        activity.get("created_at", "")
                    )
                )
            )
            activity_timestamp.setObjectName("appStatus")

            row_layout.addWidget(activity_title)
            row_layout.addWidget(activity_description)
            row_layout.addWidget(activity_timestamp)

            self.dashboard_activity.addWidget(row)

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

        # CHECK WHETHER THE APPLICATION IS ALREADY OPEN

        for window in self.workspace.subWindowList():

            if window.property("app_id") == app_id:

                if window.isMinimized():
                    window.showNormal()

                window.show()
                window.raise_()
                window.activateWindow()

                self.workspace.setActiveSubWindow(
                    window
                )

                return

        # APPLICATION TITLES

        applications = {
            "home": "Novux Dashboard",
            "launcher": "Application Launcher",
            "app_center": "Novux App Center",
            "universal_search": "Novux Search",
            "quick_settings": "Quick Settings",
            "files": "File Manager",
            "terminal": "Novux Terminal",
            "processes": "Process Manager",
            "monitor": "System Monitor",
            "performance_history": "Performance History",
            "resource_alerts": "System Resource Alerts",
            "system_diagnostics": "System Diagnostics Center",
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
            "activity_center": "System Activity Center",
        }

        title = applications.get(app_id)

        if title is None:
            return

        # CREATE APPLICATION WINDOW

        window = NovuxApplicationWindow()

        window.setObjectName(
            "applicationWindow"
        )

        window.setProperty(
            "app_id",
            app_id
        )

        window.setWindowTitle(title)

        # ======================================
        # APPLICATION INITIALIZATION
        # ======================================

        if app_id == "launcher":

            content = ApplicationLauncher()

            content.app_selected.connect(
                self.launch_from_launcher
            )

        elif app_id == "app_center":

            content = AppCenter()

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

            content = QuickSettings(
                self.settings_manager
            )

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

        elif app_id == "resource_alerts":

            content = ResourceAlerts(
                self.settings_manager,
                self.notification_manager
            )

        elif app_id == "system_diagnostics":

            content = SystemDiagnostics()

        elif app_id == "system_info":

            content = SystemInformation(
                self.java_engine
            )

        elif app_id == "security":

            content = SecurityCenter(
                self.notification_manager
            )

        elif app_id == "settings":

            content = SettingsPanel(
                self.settings_manager
            )

            self.connect_settings_controls(
                content
            )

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

        elif app_id == "activity_center":

            content = ActivityCenter(
                self.activity_manager
            )

        else:

            content = self.create_application_content(
                app_id
            )

        window.setWidget(content)

        # ======================================
        # WINDOW SIZES
        # ======================================

        large_applications = {
            "files",
            "terminal",
            "processes",
            "monitor",
            "performance_history",
            "resource_alerts",
            "system_diagnostics",
            "system_info",
            "security",
            "settings",
            "notifications",
            "launcher",
            "app_center",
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
            "activity_center",
            "home",
        }

        if app_id in large_applications:

            window.setMinimumSize(
                600,
                420
            )

            window.resize(
                950,
                650
            )

        else:

            window.setMinimumSize(
                360,
                260
            )

            window.resize(
                520,
                380
            )

        window.setAttribute(
            Qt.WidgetAttribute.WA_DeleteOnClose,
            True
        )

        # ======================================
        # ADD WINDOW TO WORKSPACE
        # ======================================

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

        self.workspace.setActiveSubWindow(
            window
        )

        # ======================================
        # ACTIVITY CENTER INTEGRATION
        # ======================================

        self.activity_manager.record_application_opened(
            title
        )

        def record_application_closed(app_title=title):

            if self._shutting_down:
                return

            try:

                if shiboken6.isValid(self.activity_manager):

                    self.activity_manager.record_application_closed(
                        app_title
                    )

            except RuntimeError:
                pass

        window.on_close_callback = record_application_closed

        # WINDOW SNAP CLEANUP

        window.destroyed.connect(
            lambda obj=None, w=window:
            self.window_snap_manager.forget_window(w)
        )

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

        script_path = os.path.abspath(
            sys.argv[0]
        )

        arguments = [
            script_path,
            *sys.argv[1:]
        ]

        result = QProcess.startDetached(
            sys.executable,
            arguments,
            os.getcwd()
        )

        started = (
            result[0]
            if isinstance(result, tuple)
            else result
        )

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

        self.clock_label.setVisible(
            show_clock
        )

        show_status = self.settings_manager.get_setting(
            "desktop",
            "show_system_status",
            True
        )

        self.system_status_label.setVisible(
            show_status
        )

        self.cpu_status_label.setVisible(
            show_status
        )

        self.ram_status_label.setVisible(
            show_status
        )

        self.java_engine_status_label.setVisible(
            show_status
        )

        notifications_enabled = self.settings_manager.get_setting(
            "system",
            "notifications_enabled",
            True
        )

        self.notification_button.setVisible(
            notifications_enabled
        )

    # ==========================================
    # JAVA ENGINE INTEGRATION
    # ==========================================

    def start_java_engine(self):

        self.java_engine_status_label.setText(
            "JAVA ENGINE • STARTING"
        )

        self.java_engine.start()

    def handle_java_engine_started(self):

        self.java_engine_status_label.setText(
            "JAVA ENGINE • CONNECTED"
        )

        self.java_engine_status_label.setToolTip(
            "Novux Java Engine is running."
        )

        self.check_java_engine_health()

        self.java_health_timer.start(10000)

    def check_java_engine_health(self):

        if not self.java_engine.is_running():
            return

        self.java_engine.send_request(
            "health_check"
        )

    def handle_java_engine_response(self, response):

        action = response.get("action")
        status = response.get("status")

        if action == "health_check":

            if (
                status == "success"
                and response.get("health") == "healthy"
            ):

                version = response.get(
                    "version",
                    "Unknown"
                )

                self.java_engine_status_label.setText(
                    "JAVA ENGINE • HEALTHY"
                )

                self.java_engine_status_label.setToolTip(
                    f"Novux Java Engine is healthy. Version: {version}"
                )

            else:

                self.java_engine_status_label.setText(
                    "JAVA ENGINE • WARNING"
                )

                self.java_engine_status_label.setToolTip(
                    response.get(
                        "message",
                        "Java Engine health check failed."
                    )
                )

    def handle_java_engine_stopped(self):

        self.java_health_timer.stop()

        self.java_engine_status_label.setText(
            "JAVA ENGINE • OFFLINE"
        )

        self.java_engine_status_label.setToolTip(
            "Novux Java Engine is not running."
        )

    def handle_java_engine_error(self, message):

        self.java_engine_status_label.setText(
            "JAVA ENGINE • ERROR"
        )

        self.java_engine_status_label.setToolTip(
            message
        )

        print(
            f"[NOVUX JAVA ENGINE] {message}"
        )

    # ==========================================
    # JAVA ENGINE SHUTDOWN
    # ==========================================

    def closeEvent(self, event):

        self._shutting_down = True

        self.java_health_timer.stop()

        if (
            self.java_engine.process.state()
            != QProcess.ProcessState.NotRunning
        ):

            self.java_engine.stop()

            if not self.java_engine.process.waitForFinished(3000):

                self.java_engine.process.kill()

                self.java_engine.process.waitForFinished(1000)

        event.accept()

    # ==========================================
    # LIVE CLOCK
    # ==========================================

    def start_clock(self):

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.update_clock
        )

        self.timer.start(1000)

        self.update_clock()

    def update_clock(self):

        now = datetime.now()

        self.clock_label.setText(
            now.strftime("%I:%M %p  |  %b %d, %Y")
        )
