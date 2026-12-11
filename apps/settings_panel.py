from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QStackedWidget,
    QComboBox,
    QCheckBox,
    QMessageBox,
)

from apps.settings_manager import SettingsManager


class SettingsPanel(QWidget):

    settings_changed = Signal()

    def __init__(self, settings_manager=None):

        super().__init__()

        self.setObjectName("settingsPanel")

        self.settings_manager = (
            settings_manager
            if settings_manager is not None
            else SettingsManager()
        )

        self.navigation_buttons = []

        self.setup_ui()
        self.load_current_settings()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QHBoxLayout(self)

        main_layout.setContentsMargins(
            20, 20, 20, 20
        )

        main_layout.setSpacing(18)

        self.sidebar = QFrame()
        self.sidebar.setObjectName("settingsSidebar")
        self.sidebar.setFixedWidth(190)

        sidebar_layout = QVBoxLayout(self.sidebar)

        sidebar_layout.setContentsMargins(
            12, 16, 12, 16
        )

        sidebar_layout.setSpacing(8)

        logo = QLabel("✦ NOVUX")
        logo.setObjectName("settingsLogo")

        sidebar_layout.addWidget(logo)
        sidebar_layout.addSpacing(18)

        navigation_title = QLabel("SYSTEM SETTINGS")
        navigation_title.setObjectName(
            "settingsNavigationTitle"
        )

        sidebar_layout.addWidget(navigation_title)

        self.navigation_items = [
            ("General", 0),
            ("Appearance", 1),
            ("Desktop", 2),
            ("Notifications", 3),
            ("System", 4),
        ]

        self.pages = QStackedWidget()
        self.pages.setObjectName("settingsPages")

        self.create_general_page()
        self.create_appearance_page()
        self.create_desktop_page()
        self.create_notifications_page()
        self.create_system_page()

        for title, index in self.navigation_items:

            button = QPushButton(title)

            button.setObjectName(
                "settingsNavigationButton"
            )

            button.setCheckable(True)

            button.clicked.connect(
                lambda checked=False, page=index:
                self.change_page(page)
            )

            sidebar_layout.addWidget(button)
            self.navigation_buttons.append(button)

        sidebar_layout.addStretch()

        version_label = QLabel(
            "NOVUX SYSTEM\nVersion 1.0"
        )

        version_label.setObjectName("settingsVersion")

        sidebar_layout.addWidget(version_label)

        content_frame = QFrame()
        content_frame.setObjectName("settingsContent")

        content_layout = QVBoxLayout(content_frame)

        content_layout.setContentsMargins(
            22, 18, 22, 18
        )

        content_layout.setSpacing(14)

        self.page_title = QLabel("General")
        self.page_title.setObjectName(
            "settingsPageTitle"
        )

        self.page_description = QLabel(
            "Manage general preferences and application behavior."
        )

        self.page_description.setObjectName(
            "settingsPageDescription"
        )

        self.page_description.setWordWrap(True)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setObjectName("settingsSeparator")

        content_layout.addWidget(self.page_title)
        content_layout.addWidget(self.page_description)
        content_layout.addWidget(separator)
        content_layout.addWidget(self.pages)

        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(content_frame, 1)

        self.change_page(0)

    # ==========================================
    # PAGE CREATION
    # ==========================================

    def create_general_page(self):

        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setSpacing(18)

        self.startup_combo = QComboBox()

        # Display text and saved setting value.
        self.startup_options = {
            "Dashboard": "dashboard",
            "Application Launcher": "launcher",
            "System Monitor": "monitor",
            "File Manager": "files",
            "Terminal": "terminal",
            "Process Manager": "processes",
            "System Information": "system_info",
            "Quick Settings": "quick_settings",
            "Notification Center": "notifications",
            "Universal Search": "universal_search",
            "Storage Analyzer": "storage",
            "Startup Manager": "startup",
            "Novux Notes": "notes",
            "Clipboard Manager": "clipboard",
            "Novux Task Manager": "tasks",
        }

        for application_name in self.startup_options:
            self.startup_combo.addItem(application_name)

        self.startup_combo.currentTextChanged.connect(
            self.save_general_settings
        )

        layout.addWidget(
            self.create_setting_card(
                "Startup Application",
                "Choose which application should open automatically "
                "when Novux starts.",
                self.startup_combo
            )
        )

        layout.addStretch()

        self.pages.addWidget(page)

    def create_appearance_page(self):

        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setSpacing(18)

        self.theme_combo = QComboBox()

        self.theme_combo.addItems([
            "Dark",
            "Light"
        ])

        self.theme_combo.currentTextChanged.connect(
            self.save_appearance_settings
        )

        layout.addWidget(
            self.create_setting_card(
                "Interface Theme",
                "Choose the preferred Novux interface theme.",
                self.theme_combo
            )
        )

        self.accent_combo = QComboBox()

        self.accent_combo.addItems([
            "Cyan",
            "Blue",
            "Purple",
            "Green",
        ])

        self.accent_combo.currentTextChanged.connect(
            self.save_appearance_settings
        )

        layout.addWidget(
            self.create_setting_card(
                "Accent Color",
                "Choose the primary accent color used by Novux.",
                self.accent_combo
            )
        )

        self.wallpaper_combo = QComboBox()

        self.wallpaper_combo.addItems([
            "Default",
            "Midnight",
            "Deep Space",
        ])

        self.wallpaper_combo.currentTextChanged.connect(
            self.save_appearance_settings
        )

        layout.addWidget(
            self.create_setting_card(
                "Desktop Wallpaper",
                "Select a wallpaper preference for the desktop.",
                self.wallpaper_combo
            )
        )

        layout.addStretch()

        self.pages.addWidget(page)

    def create_desktop_page(self):

        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setSpacing(18)

        self.desktop_icons_checkbox = QCheckBox(
            "Show desktop shortcuts"
        )

        self.clock_checkbox = QCheckBox(
            "Show desktop clock"
        )

        self.status_checkbox = QCheckBox(
            "Show system status"
        )

        for checkbox in (
            self.desktop_icons_checkbox,
            self.clock_checkbox,
            self.status_checkbox,
        ):

            checkbox.stateChanged.connect(
                self.save_desktop_settings
            )

        layout.addWidget(
            self.create_setting_card(
                "Desktop Shortcuts",
                "Control the visibility of desktop application shortcuts.",
                self.desktop_icons_checkbox
            )
        )

        layout.addWidget(
            self.create_setting_card(
                "Desktop Clock",
                "Show or hide the clock on the desktop panel.",
                self.clock_checkbox
            )
        )

        layout.addWidget(
            self.create_setting_card(
                "System Status",
                "Control the visibility of system status indicators.",
                self.status_checkbox
            )
        )

        layout.addStretch()

        self.pages.addWidget(page)

    def create_notifications_page(self):

        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setSpacing(18)

        self.notifications_checkbox = QCheckBox(
            "Enable system notifications"
        )

        self.notifications_checkbox.stateChanged.connect(
            self.save_notification_settings
        )

        layout.addWidget(
            self.create_setting_card(
                "Notifications",
                "Allow Novux applications to display system notifications.",
                self.notifications_checkbox
            )
        )

        layout.addStretch()

        self.pages.addWidget(page)

    def create_system_page(self):

        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setSpacing(18)

        self.confirm_close_checkbox = QCheckBox(
            "Confirm before closing applications"
        )

        self.confirm_close_checkbox.stateChanged.connect(
            self.save_system_settings
        )

        layout.addWidget(
            self.create_setting_card(
                "Application Safety",
                "Ask for confirmation before closing applications.",
                self.confirm_close_checkbox
            )
        )

        reset_button = QPushButton(
            "Reset All Settings"
        )

        reset_button.setObjectName(
            "settingsResetButton"
        )

        reset_button.clicked.connect(
            self.reset_all_settings
        )

        layout.addWidget(
            self.create_setting_card(
                "Configuration Reset",
                "Restore Novux preferences to their default values.",
                reset_button
            )
        )

        layout.addStretch()

        self.pages.addWidget(page)

    # ==========================================
    # SETTING CARD
    # ==========================================

    def create_setting_card(
        self,
        title,
        description,
        control
    ):

        card = QFrame()
        card.setObjectName("settingsCard")

        layout = QVBoxLayout(card)

        layout.setContentsMargins(
            16, 14, 16, 14
        )

        layout.setSpacing(8)

        title_label = QLabel(title)
        title_label.setObjectName(
            "settingsCardTitle"
        )

        description_label = QLabel(description)

        description_label.setObjectName(
            "settingsCardDescription"
        )

        description_label.setWordWrap(True)

        layout.addWidget(title_label)
        layout.addWidget(description_label)
        layout.addWidget(control)

        return card

    # ==========================================
    # NAVIGATION
    # ==========================================

    def change_page(self, index):

        if index < 0 or index >= self.pages.count():
            return

        self.pages.setCurrentIndex(index)

        titles = [
            "General",
            "Appearance",
            "Desktop",
            "Notifications",
            "System",
        ]

        descriptions = [
            "Manage general preferences and application behavior.",
            "Customize the appearance of your Novux environment.",
            "Configure desktop visibility and preferences.",
            "Manage application and system notifications.",
            "Configure system behavior and settings.",
        ]

        self.page_title.setText(
            titles[index]
        )

        self.page_description.setText(
            descriptions[index]
        )

        for button_index, button in enumerate(
            self.navigation_buttons
        ):

            button.setChecked(
                button_index == index
            )

    # ==========================================
    # LOAD SAVED SETTINGS
    # ==========================================

    def load_current_settings(self):

        controls = [
            self.startup_combo,
            self.theme_combo,
            self.accent_combo,
            self.wallpaper_combo,
            self.desktop_icons_checkbox,
            self.clock_checkbox,
            self.status_checkbox,
            self.notifications_checkbox,
            self.confirm_close_checkbox,
        ]

        for control in controls:
            control.blockSignals(True)

        # STARTUP APPLICATION
        startup = self.settings_manager.get_setting(
            "system",
            "startup_app",
            "dashboard"
        )

        startup_display = "Dashboard"

        for display_name, setting_value in (
            self.startup_options.items()
        ):

            if setting_value == startup:
                startup_display = display_name
                break

        self.startup_combo.setCurrentText(
            startup_display
        )

        # THEME
        theme = self.settings_manager.get_setting(
            "appearance",
            "theme",
            "dark"
        )

        self.theme_combo.setCurrentText(
            theme.capitalize()
        )

        # ACCENT COLOR
        accent = self.settings_manager.get_setting(
            "appearance",
            "accent_color",
            "#48DDF5"
        )

        accent_options = {
            "#48DDF5": "Cyan",
            "#3B82F6": "Blue",
            "#A78BFA": "Purple",
            "#65E6B4": "Green",
        }

        self.accent_combo.setCurrentText(
            accent_options.get(accent, "Cyan")
        )

        # WALLPAPER
        wallpaper = self.settings_manager.get_setting(
            "appearance",
            "wallpaper",
            "default"
        )

        wallpaper_options = {
            "default": "Default",
            "midnight": "Midnight",
            "deep_space": "Deep Space",
        }

        self.wallpaper_combo.setCurrentText(
            wallpaper_options.get(wallpaper, "Default")
        )

        # DESKTOP
        self.desktop_icons_checkbox.setChecked(
            self.settings_manager.get_setting(
                "desktop",
                "show_desktop_icons",
                True
            )
        )

        self.clock_checkbox.setChecked(
            self.settings_manager.get_setting(
                "desktop",
                "show_clock",
                True
            )
        )

        self.status_checkbox.setChecked(
            self.settings_manager.get_setting(
                "desktop",
                "show_system_status",
                True
            )
        )

        # NOTIFICATIONS
        self.notifications_checkbox.setChecked(
            self.settings_manager.get_setting(
                "system",
                "notifications_enabled",
                True
            )
        )

        # SYSTEM
        self.confirm_close_checkbox.setChecked(
            self.settings_manager.get_setting(
                "system",
                "confirm_before_closing",
                True
            )
        )

        for control in controls:
            control.blockSignals(False)

    # ==========================================
    # SAVE SETTINGS
    # ==========================================

    def save_general_settings(self):

        value = self.startup_options.get(
            self.startup_combo.currentText(),
            "dashboard"
        )

        self.settings_manager.set_setting(
            "system",
            "startup_app",
            value
        )

        self.settings_changed.emit()

    def save_appearance_settings(self):

        theme = self.theme_combo.currentText().lower()

        accent_options = {
            "Cyan": "#48DDF5",
            "Blue": "#3B82F6",
            "Purple": "#A78BFA",
            "Green": "#65E6B4",
        }

        accent = accent_options.get(
            self.accent_combo.currentText(),
            "#48DDF5"
        )

        wallpaper_options = {
            "Default": "default",
            "Midnight": "midnight",
            "Deep Space": "deep_space",
        }

        wallpaper = wallpaper_options.get(
            self.wallpaper_combo.currentText(),
            "default"
        )

        self.settings_manager.set_setting(
            "appearance",
            "theme",
            theme
        )

        self.settings_manager.set_setting(
            "appearance",
            "accent_color",
            accent
        )

        self.settings_manager.set_setting(
            "appearance",
            "wallpaper",
            wallpaper
        )

        self.settings_changed.emit()

    def save_desktop_settings(self):

        self.settings_manager.set_setting(
            "desktop",
            "show_desktop_icons",
            self.desktop_icons_checkbox.isChecked()
        )

        self.settings_manager.set_setting(
            "desktop",
            "show_clock",
            self.clock_checkbox.isChecked()
        )

        self.settings_manager.set_setting(
            "desktop",
            "show_system_status",
            self.status_checkbox.isChecked()
        )

        self.settings_changed.emit()

    def save_notification_settings(self):

        self.settings_manager.set_setting(
            "system",
            "notifications_enabled",
            self.notifications_checkbox.isChecked()
        )

        self.settings_changed.emit()

    def save_system_settings(self):

        self.settings_manager.set_setting(
            "system",
            "confirm_before_closing",
            self.confirm_close_checkbox.isChecked()
        )

        self.settings_changed.emit()

    # ==========================================
    # RESET SETTINGS
    # ==========================================

    def reset_all_settings(self):

        result = QMessageBox.question(
            self,
            "Reset Settings",
            "Are you sure you want to restore all Novux settings "
            "to their default values?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if result == QMessageBox.StandardButton.Yes:

            self.settings_manager.reset_settings()

            self.load_current_settings()

            self.settings_changed.emit()

            QMessageBox.information(
                self,
                "Settings Reset",
                "Novux settings have been restored to their defaults."
            )
