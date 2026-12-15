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

        self.previous_counters = psutil.net_io_counters()
        self.previous_time = 0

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

        self.interface_table = QTableWidget(0, 4)
        self.interface_table.setObjectName("networkMonitorTable")
        self.interface_table.setHorizontalHeaderLabels([
            "Interface", "Status", "Sent", "Received"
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
        layout.addWidget(self.interface_table, 1)

        footer = QHBoxLayout()

        self.status_label = QLabel("Monitoring network activity")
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
        value = float(value)

        for unit in ("B", "KB", "MB", "GB", "TB"):
            if value < 1024:
                return f"{value:.1f} {unit}"
            value /= 1024

        return f"{value:.1f} PB"

    @classmethod
    def format_speed(cls, value):
        return f"{cls.format_bytes(value)}/s"

    def update_network(self):
        try:
            current = psutil.net_io_counters()

            if current is None:
                self.status_label.setText(
                    "Network counters are unavailable"
                )
                return

            sent_rate = max(
                0, current.bytes_sent - self.previous_counters.bytes_sent
            )
            received_rate = max(
                0, current.bytes_recv - self.previous_counters.bytes_recv
            )

            self.download_value.setText(
                self.format_speed(received_rate)
            )
            self.upload_value.setText(
                self.format_speed(sent_rate)
            )

            self.received_value.setText(
                self.format_bytes(current.bytes_recv)
            )
            self.sent_value.setText(
                self.format_bytes(current.bytes_sent)
            )

            self.previous_counters = current

            self.update_interfaces()

            self.status_label.setText(
                "Network monitoring active · Refreshes every second"
            )

        except Exception as error:
            self.status_label.setText(
                f"Unable to read network information: {error}"
            )

    def update_interfaces(self):
        try:
            stats = psutil.net_if_stats()
            counters = psutil.net_io_counters(pernic=True)

            self.interface_table.setRowCount(0)

            for name, counter in counters.items():
                row = self.interface_table.rowCount()
                self.interface_table.insertRow(row)

                interface_stats = stats.get(name)
                is_up = (
                    interface_stats.isup
                    if interface_stats else False
                )

                values = [
                    name,
                    "Connected" if is_up else "Disconnected",
                    self.format_bytes(counter.bytes_sent),
                    self.format_bytes(counter.bytes_recv),
                ]

                for column, value in enumerate(values):
                    item = QTableWidgetItem(value)
                    self.interface_table.setItem(row, column, item)

        except Exception:
            self.status_label.setText(
                "Network interface information is unavailable"
            )

    def closeEvent(self, event):
        self.timer.stop()
        super().closeEvent(event)
