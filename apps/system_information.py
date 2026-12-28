import platform
import socket
import shutil
import uuid
import os
import subprocess

from datetime import datetime

import psutil

from core.hardware_information import HardwareInformation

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

    def __init__(self, java_engine=None):
        super().__init__()

        self.setObjectName("systemInformation")
        self.setMinimumSize(650, 500)

        self.java_engine = java_engine
        self.java_request_id = None
        self.java_information = {}

        self.hardware_information = HardwareInformation()
        self.cpu_information = {}
        self.gpu_information = []

        if self.java_engine:
            self.java_engine.response_received.connect(
                self.handle_java_response
            )

        self.setup_ui()
        self.refresh_information()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 22, 24, 22)
        main_layout.setSpacing(18)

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

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setObjectName("systemInfoScroll")

        container = QWidget()

        self.content_layout = QVBoxLayout(container)
        self.content_layout.setContentsMargins(4, 4, 4, 4)
        self.content_layout.setSpacing(16)

        self.operating_system_card = self.create_section(
            "OPERATING SYSTEM"
        )

        self.hardware_card = self.create_section(
            "PROCESSOR"
        )

        self.graphics_card = self.create_section(
            "GRAPHICS"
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

        self.java_engine_card = self.create_section(
            "JAVA ENGINE"
        )

        for card in (
            self.operating_system_card,
            self.hardware_card,
            self.graphics_card,
            self.memory_card,
            self.storage_card,
            self.network_card,
            self.runtime_card,
            self.java_engine_card,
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

    def clear_section(self, card):

        while card.info_grid.count():

            item = card.info_grid.takeAt(0)
            widget = item.widget()

            if widget:
                widget.deleteLater()

        card.info_row = 0

    # ==========================================
    # REFRESH INFORMATION
    # ==========================================

    def refresh_information(self):

        cards = [
            self.operating_system_card,
            self.hardware_card,
            self.graphics_card,
            self.memory_card,
            self.storage_card,
            self.network_card,
            self.runtime_card,
            self.java_engine_card,
        ]

        for card in cards:
            self.clear_section(card)

        self.java_information = {}
        self.java_request_id = None

        self.cpu_information = (
            self.hardware_information.get_cpu_information()
        )

        self.gpu_information = (
            self.hardware_information.get_gpu_information()
        )

        self.load_operating_system()
        self.load_processor()
        self.load_graphics()
        self.load_memory()
        self.load_storage()
        self.load_network()
        self.load_runtime()

        self.request_java_information()

        self.status_label.setText(
            "SYSTEM INFORMATION UPDATED  |  "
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

        self.add_information(
            self.operating_system_card,
            "Platform",
            platform.platform()
        )

        if platform.system() == "Windows":

            try:
                result = subprocess.run(
                    [
                        "powershell.exe",
                        "-NoProfile",
                        "-NonInteractive",
                        "-Command",
                        "(Get-CimInstance Win32_OperatingSystem | "
                        "Select-Object Caption, BuildNumber | "
                        "ConvertTo-Json -Compress)"
                    ],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=10,
                    creationflags=getattr(
                        subprocess, "CREATE_NO_WINDOW", 0
                    )
                )

                if result.returncode == 0 and result.stdout.strip():

                    import json

                    windows_info = json.loads(result.stdout)

                    self.add_information(
                        self.operating_system_card,
                        "Windows Edition",
                        windows_info.get("Caption", "Unknown")
                    )

                    self.add_information(
                        self.operating_system_card,
                        "Build Number",
                        windows_info.get("BuildNumber", "Unknown")
                    )

            except (
                subprocess.SubprocessError,
                subprocess.TimeoutExpired,
                OSError,
                ValueError
            ):
                self.add_information(
                    self.operating_system_card,
                    "Windows Details",
                    "Additional information unavailable"
                )

    # ==========================================
    # PROCESSOR
    # ==========================================

    def load_processor(self):

        cpu = self.cpu_information

        self.add_information(
            self.hardware_card,
            "Processor",
            cpu.get("name", platform.processor() or "Unknown").strip()
        )

        self.add_information(
            self.hardware_card,
            "Manufacturer",
            cpu.get("manufacturer", "Unknown")
        )

        self.add_information(
            self.hardware_card,
            "Physical Cores",
            cpu.get(
                "physical_cores",
                psutil.cpu_count(logical=False) or "Unknown"
            )
        )

        self.add_information(
            self.hardware_card,
            "Logical Cores",
            cpu.get(
                "logical_processors",
                psutil.cpu_count(logical=True) or "Unknown"
            )
        )

        max_clock = cpu.get("max_clock_mhz")

        self.add_information(
            self.hardware_card,
            "Maximum Frequency",
            f"{max_clock / 1000:.2f} GHz"
            if isinstance(max_clock, (int, float))
            else "Not available"
        )

        current_clock = psutil.cpu_freq()

        self.add_information(
            self.hardware_card,
            "Current Frequency",
            f"{current_clock.current / 1000:.2f} GHz"
            if current_clock
            else "Not available"
        )

        self.add_information(
            self.hardware_card,
            "Current CPU Usage",
            f"{psutil.cpu_percent(interval=0.2):.1f}%"
        )

    # ==========================================
    # GRAPHICS
    # ==========================================

    def load_graphics(self):

        if not self.gpu_information:

            self.add_information(
                self.graphics_card,
                "Graphics",
                "No graphics devices detected"
            )

            return

        for index, gpu in enumerate(self.gpu_information, start=1):

            name = gpu.get("name", "Unknown")

            self.add_information(
                self.graphics_card,
                f"Graphics Device {index}",
                name
            )

            self.add_information(
                self.graphics_card,
                "Manufacturer",
                gpu.get("manufacturer", "Unknown")
            )

            self.add_information(
                self.graphics_card,
                "Driver Version",
                gpu.get("driver_version", "Unknown")
            )

            self.add_information(
                self.graphics_card,
                "Video Processor",
                gpu.get("video_processor", "Unknown")
            )

            if index < len(self.gpu_information):

                self.add_information(
                    self.graphics_card,
                    " ",
                    " "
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

        partitions = psutil.disk_partitions(
            all=False
        )

        detected_drives = set()

        for partition in partitions:

            root = partition.mountpoint

            if root in detected_drives:
                continue

            detected_drives.add(root)

            try:
                disk = shutil.disk_usage(root)

                usage = (
                    disk.used / disk.total * 100
                    if disk.total else 0
                )

                self.add_information(
                    self.storage_card,
                    "Drive",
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

                self.add_information(
                    self.storage_card,
                    "Storage Usage",
                    f"{usage:.1f}%"
                )

                self.add_information(
                    self.storage_card,
                    " ",
                    " "
                )

            except OSError:
                continue

        if not detected_drives:

            self.add_information(
                self.storage_card,
                "Storage",
                "No accessible drives detected"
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

        active_interfaces = []

        for name, stats in network.items():

            if not stats.isup:
                continue

            speed = (
                f"{stats.speed} Mbps"
                if stats.speed > 0
                else "Speed unavailable"
            )

            active_interfaces.append(
                f"{name} ({speed})"
            )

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
    # JAVA ENGINE INFORMATION
    # ==========================================

    def request_java_information(self):

        self.clear_section(self.java_engine_card)

        if not self.java_engine:

            self.add_information(
                self.java_engine_card,
                "Connection",
                "Java Engine integration unavailable"
            )

            return

        if not self.java_engine.is_running():

            self.add_information(
                self.java_engine_card,
                "Connection",
                "Java Engine is offline"
            )

            return

        self.java_request_id = str(uuid.uuid4())

        self.add_information(
            self.java_engine_card,
            "Connection",
            "Requesting system information..."
        )

        self.java_engine.send_request(
            "system_info",
            request_id=self.java_request_id
        )

    def handle_java_response(self, response):

        if response.get("request_id") != self.java_request_id:
            return

        if response.get("action") != "system_info":
            return

        if response.get("status") != "success":

            self.clear_section(self.java_engine_card)

            self.add_information(
                self.java_engine_card,
                "Connection",
                "Unable to retrieve Java Engine information"
            )

            self.status_label.setText(
                "JAVA SYSTEM INFORMATION REQUEST FAILED"
            )

            return

        self.java_information = response
        self.display_java_information()

    def display_java_information(self):

        card = self.java_engine_card

        self.clear_section(card)

        info = self.java_information

        self.add_information(
            card,
            "Connection",
            "CONNECTED"
        )

        fields = [
            ("Engine", "engine"),
            ("Engine Version", "engine_version"),
            ("Operating System", "operating_system"),
            ("OS Version", "os_version"),
            ("Architecture", "architecture"),
            ("Java Version", "java_version"),
            ("Java Runtime", "java_runtime_version"),
            ("Java Vendor", "java_vendor"),
            ("Java VM", "java_vm_name"),
            ("Java VM Version", "java_vm_version"),
            ("Java VM Vendor", "java_vm_vendor"),
            ("Available Processors", "available_processors"),
            ("Java Home", "java_home"),
            ("Default Timezone", "default_timezone"),
            ("File Encoding", "file_encoding"),
        ]

        for label, key in fields:

            self.add_information(
                card,
                label,
                info.get(key, "Unknown")
            )

        memory_fields = [
            ("JVM Memory Used", "jvm_memory_used_mb"),
            ("JVM Memory Free", "jvm_memory_free_mb"),
            ("JVM Memory Total", "jvm_memory_total_mb"),
            ("JVM Maximum Memory", "jvm_memory_max_mb"),
        ]

        for label, key in memory_fields:

            value = info.get(key)

            self.add_information(
                card,
                label,
                f"{value:.2f} MB"
                if isinstance(value, (int, float))
                else "Unknown"
            )

        uptime_ms = info.get("uptime_ms", 0)

        self.add_information(
            card,
            "Java Engine Uptime",
            f"{uptime_ms / 1000:.1f} seconds"
            if isinstance(uptime_ms, (int, float))
            else "Unknown"
        )

        load_average = info.get(
            "system_load_average", -1
        )

        self.add_information(
            card,
            "System Load Average",
            f"{load_average:.2f}"
            if isinstance(load_average, (int, float))
            and load_average >= 0
            else "Not supported"
        )

        self.status_label.setText(
            "SYSTEM INFORMATION UPDATED - JAVA ENGINE CONNECTED"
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
            ("GRAPHICS", self.graphics_card),
            ("MEMORY", self.memory_card),
            ("STORAGE", self.storage_card),
            ("NETWORK", self.network_card),
            ("SYSTEM RUNTIME", self.runtime_card),
            ("JAVA ENGINE", self.java_engine_card),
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
