import time
import psutil

from datetime import datetime

from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QTableWidget, QTableWidgetItem,
    QHeaderView
)


class NetworkManager(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("networkManager")

        self.previous_counters = psutil.net_io_counters(pernic=True)
        self.previous_time = time.monotonic()

        self.setup_ui()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.refresh_network)
        self.timer.start(1000)

        self.refresh_network()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)

        title = QLabel("Network Manager")
        title.setObjectName("appTitle")

        subtitle = QLabel(
            "Monitor network interfaces, traffic and data usage."
        )
        subtitle.setObjectName("appDescription")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        cards = QHBoxLayout()
        cards.setSpacing(12)

        self.sent_label = self.create_card(
            cards, "TOTAL DATA SENT", "0 B"
        )

        self.received_label = self.create_card(
            cards, "TOTAL DATA RECEIVED", "0 B"
        )

        self.interfaces_label = self.create_card(
            cards, "INTERFACES", "0"
        )

        layout.addLayout(cards)

        self.speed_label = QLabel(
            "UPLOAD: 0 B/s    DOWNLOAD: 0 B/s"
        )
        self.speed_label.setObjectName("appStatus")
        layout.addWidget(self.speed_label)

        section = QLabel("NETWORK INTERFACES")
        section.setObjectName("sectionTitle")
        layout.addWidget(section)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels([
            "Interface",
            "Status",
            "Sent",
            "Received",
            "Link Speed"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setAlternatingRowColors(True)
        layout.addWidget(self.table, 1)

        self.status_label = QLabel("NETWORK MONITORING ACTIVE")
        self.status_label.setObjectName("appStatus")
        layout.addWidget(self.status_label)

    def create_card(self, parent_layout, title, value):

        card = QFrame()
        card.setObjectName("networkCard")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(14, 12, 14, 12)

        heading = QLabel(title)
        heading.setObjectName("networkCardTitle")

        value_label = QLabel(value)
        value_label.setObjectName("networkCardValue")

        card_layout.addWidget(heading)
        card_layout.addWidget(value_label)

        parent_layout.addWidget(card)

        return value_label

    @staticmethod
    def format_bytes(value):

        units = ["B", "KB", "MB", "GB", "TB"]

        size = float(max(0, value))

        for unit in units:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size /= 1024

        return f"{size:.2f} PB"

    @classmethod
    def format_speed(cls, value):
        return f"{cls.format_bytes(value)}/s"

    def update_table_row(self, row, values):

        while self.table.rowCount() <= row:
            self.table.insertRow(self.table.rowCount())

        for column, value in enumerate(values):

            item = self.table.item(row, column)

            if item is None:
                item = QTableWidgetItem()
                self.table.setItem(row, column, item)

            item.setText(str(value))

    def refresh_network(self):

        try:
            counters = psutil.net_io_counters(pernic=True)
            interface_stats = psutil.net_if_stats()

            if counters is None:
                raise RuntimeError(
                    "Network counters are unavailable."
                )

            current_time = time.monotonic()
            elapsed = max(
                current_time - self.previous_time,
                0.001
            )

            total_sent = 0
            total_received = 0
            total_upload_rate = 0
            total_download_rate = 0

            interface_names = sorted(counters.keys())

            for name in interface_names:

                counter = counters[name]
                previous = self.previous_counters.get(name)

                if previous is not None:
                    upload_rate = max(
                        0,
                        counter.bytes_sent - previous.bytes_sent
                    ) / elapsed

                    download_rate = max(
                        0,
                        counter.bytes_recv - previous.bytes_recv
                    ) / elapsed
                else:
                    upload_rate = 0
                    download_rate = 0

                total_sent += counter.bytes_sent
                total_received += counter.bytes_recv

                total_upload_rate += upload_rate
                total_download_rate += download_rate

            self.sent_label.setText(
                self.format_bytes(total_sent)
            )

            self.received_label.setText(
                self.format_bytes(total_received)
            )

            self.interfaces_label.setText(
                str(len(interface_stats))
            )

            self.speed_label.setText(
                f"UPLOAD: {self.format_speed(total_upload_rate)}"
                f"    DOWNLOAD: {self.format_speed(total_download_rate)}"
            )

            self.table.setUpdatesEnabled(False)

            try:
                self.table.setRowCount(len(interface_names))

                for row, name in enumerate(interface_names):

                    counter = counters[name]
                    stats = interface_stats.get(name)

                    if stats is None:
                        status = "Unknown"
                        speed = "Unknown"
                    else:
                        status = (
                            "Connected"
                            if stats.isup
                            else "Disconnected"
                        )

                        speed = (
                            f"{stats.speed} Mbps"
                            if stats.speed > 0
                            else "Unknown"
                        )

                    self.update_table_row(
                        row,
                        [
                            name,
                            status,
                            self.format_bytes(counter.bytes_sent),
                            self.format_bytes(counter.bytes_recv),
                            speed
                        ]
                    )

            finally:
                self.table.setUpdatesEnabled(True)

            self.previous_counters = counters
            self.previous_time = current_time

            self.status_label.setText(
                "LAST UPDATED  /  "
                + datetime.now().strftime("%I:%M:%S %p")
            )

        except Exception as error:
            self.status_label.setText(
                f"NETWORK ERROR  /  {error}"
            )

    def closeEvent(self, event):
        self.timer.stop()
        super().closeEvent(event)
