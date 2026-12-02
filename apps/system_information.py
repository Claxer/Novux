import platform
import socket
import shutil
from datetime import datetime

import psutil

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QGridLayout,
    QScrollArea,
    QApplication,
)


class SystemInformation(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("systemInformation")
        self.setMinimumSize(650, 500)

        self.setup_ui()
        self.refresh_information()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 22, 24, 22)
        main_layout.setSpacing(18)

        # Header
        header = QHBoxLayout()

        title_layout = QVBoxLayout()

        title = QLabel("System Information")
        title.setObjectName("systemInfoTitle")

        subtitle = QLabel(
            "Hardware, software and system specifications."
        )
        subtitle.setObjectName("systemInfoSubtitle")

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)

        header.addLayout(title_layout)
        header.addStretch()

        self.refresh_button = QPushButton("Refresh")
        self.refresh_button.setObjectName("systemInfoRefresh")
        self.refresh_button.clicked.connect(
            self.refresh_information
        )

        self.copy_button = QPushButton("Copy Report")
        self.copy_button.setObjectName("systemInfoCopy")
        self.copy_button.clicked.connect(
            self.copy_report
        )

        header.addWidget(self.refresh_button)
        header.addWidget(self.copy_button)

        main_layout.addLayout(header)

        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setObjectName("systemInfoScroll")

        container = QWidget()

        self.content_layout = QVBoxLayout(container)
        self.content_layout.setContentsMargins(4, 4, 4, 4)
        self.content_layout.setSpacing(16)

        # Sections
        self.operating_system_card = self.create_section(
            "OPERATING SYSTEM"
        )

        self.hardware_card = self.create_section(
            "PROCESSOR"
        )

        self.memory_card = self.create_section(
            "MEMORY"
        )

        self.storage_card = self.create_section(
            "STORAGE"
        )

        self.network_card = self.create_section(
            "NETWORK"
        )

        self.runtime_card = self.create_section(
            "SYSTEM RUNTIME"
        )

        for card in (
            self.operating_system_card,
            self.hardware_card,
            self.memory_card,
            self.storage_card,
            self.network_card,
            self.runtime_card,
        ):
            self.content_layout.addWidget(card)

        self.content_layout.addStretch()

        scroll.setWidget(container)

        main_layout.addWidget(scroll)

        self.status_label = QLabel(
            "SYSTEM INFORMATION READY"
        )
        self.status_label.setObjectName("systemInfoStatus")

        main_layout.addWidget(self.status_label)

    # ==========================================
    # INFORMATION SECTION
    # ==========================================

    def create_section(self, heading):

        card = QFrame()
        card.setObjectName("systemInfoCard")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(12)

        title = QLabel(heading)
        title.setObjectName("systemInfoSectionTitle")

        layout.addWidget(title)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setObjectName("systemInfoSeparator")

        layout.addWidget(separator)

        grid = QGridLayout()
        grid.setHorizontalSpacing(25)
        grid.setVerticalSpacing(12)

        layout.addLayout(grid)

        card.info_grid = grid
        card.info_row = 0

        return card

    def add_information(self, card, label, value):

        name_label = QLabel(label)
        name_label.setObjectName("systemInfoLabel")

        value_label = QLabel(str(value))
        value_label.setObjectName("systemInfoValue")
        value_label.setWordWrap(True)
        value_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        row = card.info_row

        card.info_grid.addWidget(name_label, row, 0)
        card.info_grid.addWidget(value_label, row, 1)

        card.info_row += 1

    # ==========================================
    # REFRESH INFORMATION
    # ==========================================

    def refresh_information(self):

        cards = [
            self.operating_system_card,
            self.hardware_card,
            self.memory_card,
            self.storage_card,
            self.network_card,
            self.runtime_card,
        ]

        for card in cards:

            while card.info_grid.count():

                item = card.info_grid.takeAt(0)

                widget = item.widget()

                if widget:
                    widget.deleteLater()

            card.info_row = 0

        self.load_operating_system()
        self.load_processor()
        self.load_memory()
        self.load_storage()
        self.load_network()
        self.load_runtime()

        self.status_label.setText(
            "SYSTEM INFORMATION UPDATED  •  "
            + datetime.now().strftime("%I:%M:%S %p")
        )

    # ==========================================
    # OPERATING SYSTEM
    # ==========================================

    def load_operating_system(self):

        self.add_information(
            self.operating_system_card,
            "Operating System",
            platform.system()
        )

        self.add_information(
            self.operating_system_card,
            "OS Version",
            platform.version()
        )

        self.add_information(
            self.operating_system_card,
            "Release",
            platform.release()
        )

        self.add_information(
            self.operating_system_card,
            "Architecture",
            platform.architecture()[0]
        )

        self.add_information(
            self.operating_system_card,
            "Computer Name",
            socket.gethostname()
        )

        self.add_information(
            self.operating_system_card,
            "Python Version",
            platform.python_version()
        )

    # ==========================================
    # PROCESSOR
    # ==========================================

    def load_processor(self):

        self.add_information(
            self.hardware_card,
            "Processor",
            platform.processor() or "Not available"
        )

        self.add_information(
            self.hardware_card,
            "Physical Cores",
            psutil.cpu_count(logical=False) or "Unknown"
        )

        self.add_information(
            self.hardware_card,
            "Logical Cores",
            psutil.cpu_count(logical=True) or "Unknown"
        )

        self.add_information(
            self.hardware_card,
            "Current CPU Usage",
            f"{psutil.cpu_percent(interval=0.2):.1f}%"
        )

        frequency = psutil.cpu_freq()

        if frequency:

            frequency_text = (
                f"{frequency.current / 1000:.2f} GHz"
            )

        else:

            frequency_text = "Not available"

        self.add_information(
            self.hardware_card,
            "Current Frequency",
            frequency_text
        )

    # ==========================================
    # MEMORY
    # ==========================================

    def load_memory(self):

        memory = psutil.virtual_memory()

        self.add_information(
            self.memory_card,
            "Total RAM",
            f"{memory.total / (1024 ** 3):.2f} GB"
        )

        self.add_information(
            self.memory_card,
            "Used RAM",
            f"{memory.used / (1024 ** 3):.2f} GB"
        )

        self.add_information(
            self.memory_card,
            "Available RAM",
            f"{memory.available / (1024 ** 3):.2f} GB"
        )

        self.add_information(
            self.memory_card,
            "Memory Usage",
            f"{memory.percent:.1f}%"
        )

    # ==========================================
    # STORAGE
    # ==========================================

    def load_storage(self):

        drive = platform.system() == "Windows"

        if drive:
            root = "C:\\"
        else:
            root = "/"

        try:

            disk = shutil.disk_usage(root)

            self.add_information(
                self.storage_card,
                "System Drive",
                root
            )

            self.add_information(
                self.storage_card,
                "Total Capacity",
                f"{disk.total / (1024 ** 3):.2f} GB"
            )

            self.add_information(
                self.storage_card,
                "Used Space",
                f"{disk.used / (1024 ** 3):.2f} GB"
            )

            self.add_information(
                self.storage_card,
                "Free Space",
                f"{disk.free / (1024 ** 3):.2f} GB"
            )

            usage = (
                disk.used / disk.total * 100
                if disk.total else 0
            )

            self.add_information(
                self.storage_card,
                "Storage Usage",
                f"{usage:.1f}%"
            )

        except OSError:

            self.add_information(
                self.storage_card,
                "Storage",
                "Unable to retrieve information"
            )

    # ==========================================
    # NETWORK
    # ==========================================

    def load_network(self):

        self.add_information(
            self.network_card,
            "Hostname",
            socket.gethostname()
        )

        try:

            addresses = socket.getaddrinfo(
                socket.gethostname(),
                None,
                socket.AF_INET
            )

            ip_addresses = sorted({
                address[4][0]
                for address in addresses
                if not address[4][0].startswith("127.")
            })

            ip_text = (
                ", ".join(ip_addresses)
                if ip_addresses
                else "Not available"
            )

        except OSError:

            ip_text = "Not available"

        self.add_information(
            self.network_card,
            "Local IP Address",
            ip_text
        )

        network = psutil.net_if_stats()

        active_interfaces = [
            name
            for name, stats in network.items()
            if stats.isup
        ]

        self.add_information(
            self.network_card,
            "Active Interfaces",
            ", ".join(active_interfaces)
            if active_interfaces
            else "None detected"
        )

    # ==========================================
    # SYSTEM RUNTIME
    # ==========================================

    def load_runtime(self):

        boot_time = datetime.fromtimestamp(
            psutil.boot_time()
        )

        uptime = datetime.now() - boot_time

        days = uptime.days
        hours, remainder = divmod(
            uptime.seconds, 3600
        )

        minutes = remainder // 60

        self.add_information(
            self.runtime_card,
            "Last Boot",
            boot_time.strftime("%b %d, %Y  %I:%M %p")
        )

        self.add_information(
            self.runtime_card,
            "System Uptime",
            f"{days} days, {hours} hours, {minutes} minutes"
        )

    # ==========================================
    # COPY SYSTEM REPORT
    # ==========================================

    def copy_report(self):

        lines = [
            "NOVUX SYSTEM INFORMATION REPORT",
            "=" * 40,
            f"Generated: {datetime.now()}",
            "",
        ]

        sections = [
            ("OPERATING SYSTEM", self.operating_system_card),
            ("PROCESSOR", self.hardware_card),
            ("MEMORY", self.memory_card),
            ("STORAGE", self.storage_card),
            ("NETWORK", self.network_card),
            ("SYSTEM RUNTIME", self.runtime_card),
        ]

        for section_name, card in sections:

            lines.append(section_name)
            lines.append("-" * 30)

            for row in range(card.info_grid.rowCount()):

                label_item = card.info_grid.itemAtPosition(
                    row, 0
                )

                value_item = card.info_grid.itemAtPosition(
                    row, 1
                )

                if label_item and value_item:

                    label = label_item.widget().text()
                    value = value_item.widget().text()

                    lines.append(f"{label}: {value}")

            lines.append("")

        QApplication.clipboard().setText(
            "\n".join(lines)
        )

        self.status_label.setText(
            "SYSTEM REPORT COPIED TO CLIPBOARD"
        )
