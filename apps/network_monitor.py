import time
import psutil

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView
)


class NetworkMonitor(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("networkMonitor")
        self.setWindowTitle("Network Monitor")
        self.setMinimumSize(650, 480)
        self.resize(850, 600)

        self.previous_counters = psutil.net_io_counters(
            pernic=True
        ) or {}

        self.previous_time = time.monotonic()

        self.setup_ui()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_network)
        self.timer.start(1000)

        self.update_network()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 22, 22, 22)
        layout.setSpacing(15)

        title = QLabel("NETWORK MONITOR")
        title.setObjectName("networkMonitorTitle")

        subtitle = QLabel(
            "Live network traffic and interface information"
        )
        subtitle.setObjectName("networkMonitorSubtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        cards = QHBoxLayout()
        cards.setSpacing(12)

        self.download_value = self.create_card(
            cards, "DOWNLOAD SPEED", "0 B/s"
        )

        self.upload_value = self.create_card(
            cards, "UPLOAD SPEED", "0 B/s"
        )

        self.received_value = self.create_card(
            cards, "TOTAL RECEIVED", "0 B"
        )

        self.sent_value = self.create_card(
            cards, "TOTAL SENT", "0 B"
        )

        layout.addLayout(cards)

        section = QLabel("NETWORK INTERFACES")
        section.setObjectName("networkMonitorSection")
        layout.addWidget(section)

        self.interface_table = QTableWidget(0, 5)
        self.interface_table.setObjectName("networkMonitorTable")

        self.interface_table.setHorizontalHeaderLabels([
            "Interface",
            "Status",
            "Sent",
            "Received",
            "Link Speed"
        ])

        self.interface_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.interface_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.interface_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.interface_table.setAlternatingRowColors(True)

        layout.addWidget(self.interface_table, 1)

        footer = QHBoxLayout()

        self.status_label = QLabel(
            "Monitoring network activity"
        )
        self.status_label.setObjectName("networkMonitorStatus")

        refresh_button = QPushButton("Refresh")
        refresh_button.clicked.connect(self.update_network)

        footer.addWidget(self.status_label)
        footer.addStretch()
        footer.addWidget(refresh_button)

        layout.addLayout(footer)

    def create_card(self, layout, heading, value):

        card = QFrame()
        card.setObjectName("networkMonitorCard")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(12, 12, 12, 12)

        title = QLabel(heading)
        title.setObjectName("networkMonitorCardTitle")

        value_label = QLabel(value)
        value_label.setObjectName("networkMonitorValue")

        card_layout.addWidget(title)
        card_layout.addWidget(value_label)

        layout.addWidget(card)

        return value_label

    @staticmethod
    def format_bytes(value):

        value = float(max(0, value))

        for unit in ("B", "KB", "MB", "GB", "TB"):
            if value < 1024:
                return f"{value:.1f} {unit}"

            value /= 1024

        return f"{value:.1f} PB"

    @classmethod
    def format_speed(cls, value):
        return f"{cls.format_bytes(value)}/s"

    def update_interfaces(self, stats, counters):

        names = sorted(counters.keys())

        self.interface_table.setUpdatesEnabled(False)

        try:
            self.interface_table.setRowCount(len(names))

            for row, name in enumerate(names):

                counter = counters[name]
                interface_stats = stats.get(name)

                if interface_stats is None:
                    status = "Unknown"
                    speed = "Unknown"
                else:
                    status = (
                        "Connected"
                        if interface_stats.isup
                        else "Disconnected"
                    )

                    speed = (
                        f"{interface_stats.speed} Mbps"
                        if interface_stats.speed > 0
                        else "Unknown"
                    )

                values = [
                    name,
                    status,
                    self.format_bytes(counter.bytes_sent),
                    self.format_bytes(counter.bytes_recv),
                    speed
                ]

                for column, value in enumerate(values):

                    item = self.interface_table.item(
                        row,
                        column
                    )

                    if item is None:
                        item = QTableWidgetItem()
                        self.interface_table.setItem(
                            row,
                            column,
                            item
                        )

                    item.setText(value)

        finally:
            self.interface_table.setUpdatesEnabled(True)

    def update_network(self):

        try:
            current = psutil.net_io_counters()

            if current is None:
                self.status_label.setText(
                    "Network counters are unavailable"
                )
                return

            current_time = time.monotonic()

            elapsed = max(
                current_time - self.previous_time,
                0.001
            )

            sent_difference = max(
                0,
                current.bytes_sent
                - sum(
                    item.bytes_sent
                    for item in self.previous_counters.values()
                )
            )

            received_difference = max(
                0,
                current.bytes_recv
                - sum(
                    item.bytes_recv
                    for item in self.previous_counters.values()
                )
            )

            download_rate = received_difference / elapsed
            upload_rate = sent_difference / elapsed

            self.download_value.setText(
                self.format_speed(download_rate)
            )

            self.upload_value.setText(
                self.format_speed(upload_rate)
            )

            self.received_value.setText(
                self.format_bytes(current.bytes_recv)
            )

            self.sent_value.setText(
                self.format_bytes(current.bytes_sent)
            )

            counters = psutil.net_io_counters(pernic=True) or {}
            stats = psutil.net_if_stats()

            self.update_interfaces(stats, counters)

            self.previous_counters = counters
            self.previous_time = current_time

            self.status_label.setText(
                "Network monitoring active · Refreshes every second"
            )

        except Exception as error:
            self.status_label.setText(
                f"Unable to read network information: {error}"
            )

    def closeEvent(self, event):
        self.timer.stop()
        super().closeEvent(event)
