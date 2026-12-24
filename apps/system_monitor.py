import os
import platform
import time

import psutil

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QFrame, QProgressBar
)


class SystemMonitor(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("systemMonitor")
        self.setMinimumSize(600, 500)

        self.disk_path = (
            os.environ.get("SystemDrive", "C:") + "\\"
        )

        self.disk_cache = None
        self.disk_cache_time = 0
        self.disk_cache_interval = 5

        self.previous_network = None
        self.previous_network_time = time.monotonic()

        self.setup_ui()
        self.start_monitoring()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)

        title = QLabel("System Monitor")
        title.setObjectName("monitorTitle")

        subtitle = QLabel(
            "Real-time hardware performance and system information"
        )
        subtitle.setObjectName("monitorSubtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(15)

        self.cpu_card, self.cpu_value, self.cpu_bar = (
            self.create_resource_card("CPU USAGE")
        )

        self.ram_card, self.ram_value, self.ram_bar = (
            self.create_resource_card("MEMORY USAGE")
        )

        self.disk_card, self.disk_value, self.disk_bar = (
            self.create_resource_card("DISK USAGE")
        )

        cards_layout.addWidget(self.cpu_card)
        cards_layout.addWidget(self.ram_card)
        cards_layout.addWidget(self.disk_card)

        main_layout.addLayout(cards_layout)

        # NETWORK MONITORING

        network_panel = QFrame()
        network_panel.setObjectName("monitorInfoPanel")

        network_layout = QVBoxLayout(network_panel)
        network_layout.setContentsMargins(20, 18, 20, 18)
        network_layout.setSpacing(12)

        network_title = QLabel("NETWORK ACTIVITY")
        network_title.setObjectName("monitorSectionTitle")
        network_layout.addWidget(network_title)

        network_values = QHBoxLayout()
        network_values.setSpacing(20)

        upload_column = QVBoxLayout()
        download_column = QVBoxLayout()

        upload_heading = QLabel("UPLOAD SPEED")
        upload_heading.setObjectName("monitorCardTitle")

        download_heading = QLabel("DOWNLOAD SPEED")
        download_heading.setObjectName("monitorCardTitle")

        self.upload_value = QLabel("0 B/s")
        self.upload_value.setObjectName("monitorCardValue")

        self.download_value = QLabel("0 B/s")
        self.download_value.setObjectName("monitorCardValue")

        upload_column.addWidget(upload_heading)
        upload_column.addWidget(self.upload_value)

        download_column.addWidget(download_heading)
        download_column.addWidget(self.download_value)

        network_values.addLayout(upload_column)
        network_values.addLayout(download_column)

        network_layout.addLayout(network_values)

        self.network_total_label = QLabel(
            "Total Sent: 0 B | Total Received: 0 B"
        )
        self.network_total_label.setObjectName("monitorInfoLabel")

        network_layout.addWidget(self.network_total_label)
        main_layout.addWidget(network_panel)

        # SYSTEM INFORMATION

        info_panel = QFrame()
        info_panel.setObjectName("monitorInfoPanel")

        info_layout = QVBoxLayout(info_panel)
        info_layout.setContentsMargins(20, 20, 20, 20)
        info_layout.setSpacing(14)

        info_title = QLabel("SYSTEM INFORMATION")
        info_title.setObjectName("monitorSectionTitle")
        info_layout.addWidget(info_title)

        self.os_label = QLabel()
        self.processor_label = QLabel()
        self.cpu_cores_label = QLabel()
        self.ram_total_label = QLabel()
        self.disk_total_label = QLabel()

        for label in (
            self.os_label,
            self.processor_label,
            self.cpu_cores_label,
            self.ram_total_label,
            self.disk_total_label,
        ):
            label.setObjectName("monitorInfoLabel")
            label.setWordWrap(True)
            info_layout.addWidget(label)

        main_layout.addWidget(info_panel)
        main_layout.addStretch()

        self.update_system_information()

    # ==========================================
    # RESOURCE CARDS
    # ==========================================

    def create_resource_card(self, title_text):
        card = QFrame()
        card.setObjectName("monitorCard")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        title = QLabel(title_text)
        title.setObjectName("monitorCardTitle")

        value = QLabel("0%")
        value.setObjectName("monitorCardValue")

        bar = QProgressBar()
        bar.setObjectName("monitorProgress")
        bar.setRange(0, 100)
        bar.setValue(0)
        bar.setTextVisible(False)
        bar.setFixedHeight(9)

        layout.addWidget(title)
        layout.addWidget(value)
        layout.addWidget(bar)
        layout.addStretch()

        return card, value, bar

    # ==========================================
    # SYSTEM INFORMATION
    # ==========================================

    def update_system_information(self):
        try:
            memory = psutil.virtual_memory()
            processor = platform.processor() or "Unknown"

            try:
                disk = psutil.disk_usage(self.disk_path)
                disk_total = self.format_bytes(disk.total)
            except OSError:
                disk_total = "Unavailable"

            physical = psutil.cpu_count(logical=False) or "Unknown"
            logical = psutil.cpu_count(logical=True) or "Unknown"

            self.os_label.setText(
                f"Operating System: {platform.system()} "
                f"{platform.release()}"
            )

            self.processor_label.setText(
                f"Processor: {processor}"
            )

            self.cpu_cores_label.setText(
                f"CPU Cores: {physical} physical / "
                f"{logical} logical"
            )

            self.ram_total_label.setText(
                f"Installed Memory: {self.format_bytes(memory.total)}"
            )

            self.disk_total_label.setText(
                f"System Drive Capacity: {disk_total}"
            )

        except (OSError, RuntimeError, AttributeError) as error:
            self.processor_label.setText(
                f"System information unavailable: {error}"
            )

    # ==========================================
    # LIVE MONITORING
    # ==========================================

    def start_monitoring(self):
        psutil.cpu_percent(interval=None)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_statistics)
        self.timer.start(1000)

        self.update_statistics()

    def get_disk_usage(self):
        now = time.monotonic()

        if (
            self.disk_cache is None
            or now - self.disk_cache_time >= self.disk_cache_interval
        ):
            try:
                self.disk_cache = psutil.disk_usage(self.disk_path)
                self.disk_cache_time = now
            except OSError:
                self.disk_cache = None

        return self.disk_cache

    def update_statistics(self):
        try:
            cpu = max(
                0.0,
                min(100.0, psutil.cpu_percent(interval=None))
            )

            self.cpu_value.setText(f"{cpu:.1f}%")
            self.cpu_bar.setValue(round(cpu))

        except (OSError, RuntimeError):
            self.cpu_value.setText("N/A")

        try:
            memory = psutil.virtual_memory()
            ram_usage = max(0.0, min(100.0, memory.percent))

            self.ram_value.setText(f"{ram_usage:.1f}%")
            self.ram_bar.setValue(round(ram_usage))

        except (OSError, RuntimeError):
            self.ram_value.setText("N/A")

        disk = self.get_disk_usage()

        if disk is not None:
            disk_usage = max(0.0, min(100.0, disk.percent))

            self.disk_value.setText(f"{disk_usage:.1f}%")
            self.disk_bar.setValue(round(disk_usage))
        else:
            self.disk_value.setText("N/A")
            self.disk_bar.setValue(0)

        self.update_network_statistics()

    # ==========================================
    # NETWORK MONITORING
    # ==========================================

    def update_network_statistics(self):
        try:
            current = psutil.net_io_counters()
        except (OSError, RuntimeError):
            current = None

        if current is None:
            self.upload_value.setText("Unavailable")
            self.download_value.setText("Unavailable")
            self.network_total_label.setText(
                "Network counters are unavailable."
            )
            self.previous_network = None
            self.previous_network_time = time.monotonic()
            return

        now = time.monotonic()
        elapsed = max(now - self.previous_network_time, 0.001)

        if self.previous_network is None:
            upload_speed = 0
            download_speed = 0
        else:
            sent = max(
                0,
                current.bytes_sent - self.previous_network.bytes_sent
            )

            received = max(
                0,
                current.bytes_recv - self.previous_network.bytes_recv
            )

            upload_speed = sent / elapsed
            download_speed = received / elapsed

        self.upload_value.setText(
            self.format_speed(upload_speed)
        )

        self.download_value.setText(
            self.format_speed(download_speed)
        )

        self.network_total_label.setText(
            f"Total Sent: {self.format_bytes(current.bytes_sent)}"
            f" | Total Received: {self.format_bytes(current.bytes_recv)}"
        )

        self.previous_network = current
        self.previous_network_time = now

    # ==========================================
    # UTILITIES
    # ==========================================

    @staticmethod
    def format_bytes(value):
        value = float(value)

        for unit in ("B", "KB", "MB", "GB", "TB"):
            if value < 1024:
                return f"{value:.2f} {unit}"
            value /= 1024

        return f"{value:.2f} PB"

    @staticmethod
    def format_speed(value):
        value = float(value)

        for unit in ("B/s", "KB/s", "MB/s", "GB/s"):
            if value < 1024:
                return f"{value:.2f} {unit}"
            value /= 1024

        return f"{value:.2f} TB/s"

    # ==========================================
    # CLEANUP
    # ==========================================

    def closeEvent(self, event):
        if hasattr(self, "timer"):
            self.timer.stop()

        super().closeEvent(event)
