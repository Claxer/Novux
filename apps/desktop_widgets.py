
import os
import time

import psutil

from datetime import datetime

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QFrame,
    QProgressBar,
    QPushButton,
)


class DesktopWidgets(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("desktopWidgets")

        self.boot_time = psutil.boot_time()

        self.setup_ui()
        self.start_updates()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            25, 25, 25, 25
        )

        main_layout.setSpacing(18)

        # Header
        header = QHBoxLayout()

        title_section = QVBoxLayout()

        title = QLabel("Desktop Widgets")
        title.setObjectName("widgetTitle")

        subtitle = QLabel(
            "Your system information at a glance."
        )

        subtitle.setObjectName("widgetSubtitle")

        title_section.addWidget(title)
        title_section.addWidget(subtitle)

        header.addLayout(title_section)
        header.addStretch()

        self.refresh_button = QPushButton(
            "↻ Refresh"
        )

        self.refresh_button.clicked.connect(
            self.update_widgets
        )

        header.addWidget(self.refresh_button)

        main_layout.addLayout(header)

        # Clock panel
        self.clock_card = self.create_card()

        clock_layout = QVBoxLayout(
            self.clock_card
        )

        clock_layout.setContentsMargins(
            22, 20, 22, 20
        )

        clock_layout.setSpacing(8)

        clock_heading = QLabel("LOCAL TIME")
        clock_heading.setObjectName("widgetHeading")

        self.clock_label = QLabel("--:--:--")
        self.clock_label.setObjectName("widgetClock")

        self.date_label = QLabel("--")
        self.date_label.setObjectName("widgetDate")

        clock_layout.addWidget(clock_heading)
        clock_layout.addWidget(self.clock_label)
        clock_layout.addWidget(self.date_label)

        main_layout.addWidget(self.clock_card)

        # Resource widgets
        resource_grid = QGridLayout()

        resource_grid.setSpacing(14)

        self.cpu_card = self.create_resource_card(
            "PROCESSOR",
            "CPU",
        )

        self.ram_card = self.create_resource_card(
            "MEMORY",
            "RAM",
        )

        self.disk_card = self.create_resource_card(
            "STORAGE",
            "DISK",
        )

        resource_grid.addWidget(
            self.cpu_card, 0, 0
        )

        resource_grid.addWidget(
            self.ram_card, 0, 1
        )

        resource_grid.addWidget(
            self.disk_card, 1, 0, 1, 2
        )

        main_layout.addLayout(resource_grid)

        # System information panel
        self.info_card = self.create_card()

        info_layout = QVBoxLayout(
            self.info_card
        )

        info_layout.setContentsMargins(
            20, 18, 20, 18
        )

        info_layout.setSpacing(12)

        info_title = QLabel("SYSTEM INFORMATION")
        info_title.setObjectName("widgetHeading")

        self.uptime_label = QLabel()
        self.uptime_label.setObjectName("widgetInfo")

        self.platform_label = QLabel()
        self.platform_label.setObjectName("widgetInfo")

        self.python_label = QLabel()
        self.python_label.setObjectName("widgetInfo")

        info_layout.addWidget(info_title)
        info_layout.addWidget(self.uptime_label)
        info_layout.addWidget(self.platform_label)
        info_layout.addWidget(self.python_label)

        main_layout.addWidget(self.info_card)

        main_layout.addStretch()

        self.update_widgets()

    # ==========================================
    # CARD CREATION
    # ==========================================

    def create_card(self):

        card = QFrame()

        card.setObjectName("widgetCard")

        return card

    def create_resource_card(self, heading, identifier):

        card = self.create_card()

        layout = QVBoxLayout(card)

        layout.setContentsMargins(
            20, 18, 20, 18
        )

        layout.setSpacing(10)

        title = QLabel(heading)

        title.setObjectName("widgetHeading")

        value = QLabel("0%")

        value.setObjectName("widgetValue")

        description = QLabel("Loading...")
        description.setObjectName("widgetInfo")

        progress = QProgressBar()

        progress.setRange(0, 100)
        progress.setValue(0)
        progress.setTextVisible(False)
        progress.setFixedHeight(9)

        layout.addWidget(title)
        layout.addWidget(value)
        layout.addWidget(progress)
        layout.addWidget(description)

        card.value_label = value
        card.progress_bar = progress
        card.description_label = description
        card.identifier = identifier

        return card

    # ==========================================
    # SYSTEM UPDATES
    # ==========================================

    def start_updates(self):

        self.update_timer = QTimer(self)

        self.update_timer.timeout.connect(
            self.update_widgets
        )

        self.update_timer.start(2000)

    def update_widgets(self):

        self.update_clock()
        self.update_cpu()
        self.update_memory()
        self.update_storage()
        self.update_system_information()

    # ==========================================
    # CLOCK
    # ==========================================

    def update_clock(self):

        now = datetime.now()

        self.clock_label.setText(
            now.strftime("%I:%M:%S %p")
        )

        self.date_label.setText(
            now.strftime("%A, %B %d, %Y")
        )

    # ==========================================
    # CPU
    # ==========================================

    def update_cpu(self):

        usage = psutil.cpu_percent()

        self.cpu_card.value_label.setText(
            f"{usage:.1f}%"
        )

        self.cpu_card.progress_bar.setValue(
            int(usage)
        )

        self.cpu_card.description_label.setText(
            f"{psutil.cpu_count(logical=True)} logical processors"
        )

    # ==========================================
    # MEMORY
    # ==========================================

    def update_memory(self):

        memory = psutil.virtual_memory()

        usage = memory.percent

        used_gb = memory.used / (1024 ** 3)
        total_gb = memory.total / (1024 ** 3)
        available_gb = memory.available / (1024 ** 3)

        self.ram_card.value_label.setText(
            f"{usage:.1f}%"
        )

        self.ram_card.progress_bar.setValue(
            int(usage)
        )

        self.ram_card.description_label.setText(
            f"{used_gb:.1f} GB used / "
            f"{total_gb:.1f} GB total"
        )

    # ==========================================
    # STORAGE
    # ==========================================

    def update_storage(self):

        try:

            drive = os.environ.get(
                "SystemDrive",
                "C:"
            )

            disk = psutil.disk_usage(drive + "\\")

            usage = disk.percent

            used_gb = disk.used / (1024 ** 3)
            total_gb = disk.total / (1024 ** 3)
            free_gb = disk.free / (1024 ** 3)

            self.disk_card.value_label.setText(
                f"{usage:.1f}%"
            )

            self.disk_card.progress_bar.setValue(
                int(usage)
            )

            self.disk_card.description_label.setText(
                f"{used_gb:.1f} GB used / "
                f"{total_gb:.1f} GB total  •  "
                f"{free_gb:.1f} GB free"
            )

        except (OSError, PermissionError):

            self.disk_card.description_label.setText(
                "Storage information unavailable."
            )

    # ==========================================
    # SYSTEM INFORMATION
    # ==========================================

    def update_system_information(self):

        uptime_seconds = int(
            time.time() - self.boot_time
        )

        days, remainder = divmod(
            uptime_seconds, 86400
        )

        hours, remainder = divmod(
            remainder, 3600
        )

        minutes, seconds = divmod(
            remainder, 60
        )

        self.uptime_label.setText(
            f"UPTIME: {days} days, "
            f"{hours} hours, {minutes} minutes"
        )

        self.platform_label.setText(
            f"PLATFORM: {os.name.upper()}"
        )

        self.python_label.setText(
            f"PYTHON: {__import__('sys').version.split()[0]}"
        )
