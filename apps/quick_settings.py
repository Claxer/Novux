import psutil

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QCheckBox,
    QComboBox,
    QFrame,
    QProgressBar,
)


class QuickSettings(QWidget):

    settings_changed = Signal()

    def __init__(self, settings_manager):
        super().__init__()

        self.settings_manager = settings_manager

        self.setObjectName("quickSettings")

        self.setup_ui()
        self.load_settings()
        self.start_system_updates()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(18)

        # Header
        header_layout = QHBoxLayout()

        title = QLabel("Quick Settings")
        title.setObjectName("quickSettingsTitle")

        subtitle = QLabel("Manage your desktop preferences")
        subtitle.setObjectName("quickSettingsSubtitle")

        header_text = QVBoxLayout()
        header_text.addWidget(title)
        header_text.addWidget(subtitle)

        header_layout.addLayout(header_text)
        header_layout.addStretch()

        refresh_button = QPushButton("Refresh")
        refresh_button.setObjectName("quickSettingsRefresh")
        refresh_button.clicked.connect(self.update_system_information)

        header_layout.addWidget(refresh_button)

        main_layout.addLayout(header_layout)

        # System overview
        overview_title = QLabel("SYSTEM OVERVIEW")
        overview_title.setObjectName("quickSettingsSection")

        main_layout.addWidget(overview_title)

        overview_layout = QGridLayout()
        overview_layout.setSpacing(12)

        self.cpu_card = self.create_usage_card("CPU USAGE")
        self.ram_card = self.create_usage_card("MEMORY USAGE")
        self.disk_card = self.create_usage_card("DISK USAGE")

        overview_layout.addWidget(self.cpu_card, 0, 0)
        overview_layout.addWidget(self.ram_card, 0, 1)
        overview_layout.addWidget(self.disk_card, 1, 0, 1, 2)

        main_layout.addLayout(overview_layout)

        # Desktop controls
        desktop_title = QLabel("DESKTOP CONTROLS")
        desktop_title.setObjectName("quickSettingsSection")

        main_layout.addWidget(desktop_title)

        desktop_card = QFrame()
        desktop_card.setObjectName("quickSettingsCard")

        desktop_layout = QVBoxLayout(desktop_card)
        desktop_layout.setContentsMargins(18, 15, 18, 15)
        desktop_layout.setSpacing(13)

        self.icons_checkbox = self.create_checkbox(
            "Show desktop shortcuts",
            "desktop",
            "show_desktop_icons"
        )

        self.clock_checkbox = self.create_checkbox(
            "Show desktop clock",
            "desktop",
            "show_clock"
        )

        self.status_checkbox = self.create_checkbox(
            "Show system status indicators",
            "desktop",
            "show_system_status"
        )

        self.notifications_checkbox = self.create_checkbox(
            "Enable notifications",
            "system",
            "notifications_enabled"
        )

        desktop_layout.addWidget(self.icons_checkbox)
        desktop_layout.addWidget(self.clock_checkbox)
        desktop_layout.addWidget(self.status_checkbox)
        desktop_layout.addWidget(self.notifications_checkbox)

        main_layout.addWidget(desktop_card)

        # Appearance controls
        appearance_title = QLabel("APPEARANCE")
        appearance_title.setObjectName("quickSettingsSection")

        main_layout.addWidget(appearance_title)

        appearance_card = QFrame()
        appearance_card.setObjectName("quickSettingsCard")

        appearance_layout = QGridLayout(appearance_card)
        appearance_layout.setContentsMargins(18, 18, 18, 18)
        appearance_layout.setSpacing(12)

        theme_label = QLabel("Interface Theme")
        accent_label = QLabel("Accent Color")

        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Dark", "Light"])
        self.theme_combo.setObjectName("quickSettingsCombo")

        self.accent_combo = QComboBox()
        self.accent_combo.addItem("Cyan", "#48DDF5")
        self.accent_combo.addItem("Blue", "#6991FF")
        self.accent_combo.addItem("Purple", "#A879FF")
        self.accent_combo.addItem("Green", "#42D6A4")
        self.accent_combo.setObjectName("quickSettingsCombo")

        self.theme_combo.currentTextChanged.connect(
            self.save_theme
        )

        self.accent_combo.currentIndexChanged.connect(
            self.save_accent
        )

        appearance_layout.addWidget(theme_label, 0, 0)
        appearance_layout.addWidget(self.theme_combo, 0, 1)
        appearance_layout.addWidget(accent_label, 1, 0)
        appearance_layout.addWidget(self.accent_combo, 1, 1)

        main_layout.addWidget(appearance_card)

        # Bottom information
        self.status_label = QLabel(
            "NOVUX QUICK SETTINGS  /  READY"
        )
        self.status_label.setObjectName("quickSettingsStatus")

        main_layout.addStretch()
        main_layout.addWidget(self.status_label)

    # ==========================================
    # SYSTEM USAGE CARDS
    # ==========================================

    def create_usage_card(self, title):

        card = QFrame()
        card.setObjectName("quickSettingsUsageCard")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(16, 15, 16, 15)
        layout.setSpacing(10)

        title_label = QLabel(title)
        title_label.setObjectName("quickSettingsCardTitle")

        value_label = QLabel("0%")
        value_label.setObjectName("quickSettingsUsageValue")

        progress = QProgressBar()
        progress.setRange(0, 100)
        progress.setValue(0)
        progress.setTextVisible(False)
        progress.setObjectName("quickSettingsProgress")

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addWidget(progress)

        card.value_label = value_label
        card.progress_bar = progress

        return card

    # ==========================================
    # UPDATE SYSTEM INFORMATION
    # ==========================================

    def update_system_information(self):

        try:
            cpu_usage = psutil.cpu_percent()
            memory_usage = psutil.virtual_memory().percent

            partitions = psutil.disk_partitions()

            if partitions:
                disk_usage = psutil.disk_usage(
                    partitions[0].mountpoint
                ).percent
            else:
                disk_usage = 0

            # CPU
            self.cpu_card.value_label.setText(
                f"{cpu_usage:.1f}%"
            )

            self.cpu_card.progress_bar.setValue(
                int(cpu_usage)
            )

            # Memory
            self.ram_card.value_label.setText(
                f"{memory_usage:.1f}%"
            )

            self.ram_card.progress_bar.setValue(
                int(memory_usage)
            )

            # Disk
            self.disk_card.value_label.setText(
                f"{disk_usage:.1f}%"
            )

            self.disk_card.progress_bar.setValue(
                int(disk_usage)
            )

            self.status_label.setText(
                "NOVUX QUICK SETTINGS  /  SYSTEM DATA UPDATED"
            )

        except Exception as error:

            self.status_label.setText(
                f"SYSTEM UPDATE ERROR: {error}"
            )

    def start_system_updates(self):

        self.system_timer = QTimer(self)

        self.system_timer.timeout.connect(
            self.update_system_information
        )

        self.system_timer.start(2000)

        self.update_system_information()

    # ==========================================
    # SETTINGS CONTROLS
    # ==========================================

    def create_checkbox(self, label, section, key):

        checkbox = QCheckBox(label)
        checkbox.setObjectName("quickSettingsCheckbox")

        checkbox.toggled.connect(
            lambda checked, s=section, k=key:
            self.save_setting(s, k, checked)
        )

        return checkbox

    def save_setting(self, section, key, value):

        self.settings_manager.set_setting(
            section,
            key,
            value
        )

        self.settings_changed.emit()

        self.status_label.setText(
            "NOVUX QUICK SETTINGS  /  PREFERENCES SAVED"
        )

    def save_theme(self, theme):

        if not theme:
            return

        self.settings_manager.set_setting(
            "appearance",
            "theme",
            theme.lower()
        )

        self.settings_changed.emit()

        self.status_label.setText(
            "NOVUX QUICK SETTINGS  /  THEME UPDATED"
        )

    def save_accent(self):

        color = self.accent_combo.currentData()

        if not color:
            return

        self.settings_manager.set_setting(
            "appearance",
            "accent_color",
            color
        )

        self.settings_changed.emit()

        self.status_label.setText(
            "NOVUX QUICK SETTINGS  /  ACCENT COLOR UPDATED"
        )

    # ==========================================
    # LOAD SAVED SETTINGS
    # ==========================================

    def load_settings(self):

        # Prevent saving settings while loading them.
        self.icons_checkbox.blockSignals(True)
        self.clock_checkbox.blockSignals(True)
        self.status_checkbox.blockSignals(True)
        self.notifications_checkbox.blockSignals(True)
        self.theme_combo.blockSignals(True)
        self.accent_combo.blockSignals(True)

        self.icons_checkbox.setChecked(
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

        self.notifications_checkbox.setChecked(
            self.settings_manager.get_setting(
                "system",
                "notifications_enabled",
                True
            )
        )

        theme = self.settings_manager.get_setting(
            "appearance",
            "theme",
            "dark"
        )

        self.theme_combo.setCurrentText(
            str(theme).capitalize()
        )

        accent = self.settings_manager.get_setting(
            "appearance",
            "accent_color",
            "#48DDF5"
        )

        accent_index = self.accent_combo.findData(accent)

        if accent_index >= 0:
            self.accent_combo.setCurrentIndex(accent_index)

        self.icons_checkbox.blockSignals(False)
        self.clock_checkbox.blockSignals(False)
        self.status_checkbox.blockSignals(False)
        self.notifications_checkbox.blockSignals(False)
        self.theme_combo.blockSignals(False)
        self.accent_combo.blockSignals(False)
