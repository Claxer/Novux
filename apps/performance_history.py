from collections import deque
from datetime import datetime
import os
import time

import psutil

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QSizePolicy,
)


class UsageChart(QWidget):

    def __init__(self, title, color):
        super().__init__()

        self.title = title
        self.color = QColor(color)
        self.values = deque(maxlen=60)

        self.setMinimumHeight(165)
        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

    def add_value(self, value):
        self.values.append(max(0, min(100, value)))
        self.update()

    def clear(self):
        self.values.clear()
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.fillRect(
            self.rect(),
            QColor("#101827")
        )

        chart_rect = self.rect().adjusted(
            14, 28, -14, -20
        )

        painter.setPen(QColor("#26354D"))

        for i in range(5):
            y = chart_rect.top() + (
                chart_rect.height() * i / 4
            )

            painter.drawLine(
                int(chart_rect.left()),
                int(y),
                int(chart_rect.right()),
                int(y)
            )

        painter.setPen(QColor("#A3B2CE"))

        painter.drawText(
            14,
            20,
            self.title
        )

        painter.drawText(
            14,
            int(chart_rect.bottom() + 15),
            "0%"
        )

        painter.drawText(
            int(chart_rect.right() - 35),
            int(chart_rect.bottom() + 15),
            "100%"
        )

        if not self.values:
            painter.setPen(QColor("#71819D"))

            painter.drawText(
                chart_rect,
                Qt.AlignmentFlag.AlignCenter,
                "Collecting performance data..."
            )

            painter.end()
            return

        if len(self.values) == 1:
            x = chart_rect.center().x()
            y = chart_rect.bottom() - (
                self.values[0] / 100
            ) * chart_rect.height()

            painter.setPen(QPen(self.color, 5))
            painter.drawPoint(int(x), int(y))
            painter.end()
            return

        path = QPainterPath()
        values = list(self.values)

        for index, value in enumerate(values):
            x = chart_rect.left() + (
                index / (len(values) - 1)
            ) * chart_rect.width()

            y = chart_rect.bottom() - (
                value / 100
            ) * chart_rect.height()

            if index == 0:
                path.moveTo(x, y)
            else:
                path.lineTo(x, y)

        painter.setPen(
            QPen(
                self.color,
                2.5,
                Qt.PenStyle.SolidLine,
                Qt.PenCapStyle.RoundCap,
                Qt.PenJoinStyle.RoundJoin
            )
        )

        painter.drawPath(path)
        painter.end()


class PerformanceHistory(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("performanceHistory")

        self.history_limit = 60
        self.paused = False

        self.cpu_history = deque(maxlen=self.history_limit)
        self.ram_history = deque(maxlen=self.history_limit)
        self.disk_history = deque(maxlen=self.history_limit)

        self.disk_path = os.environ.get(
            "SystemDrive",
            "C:"
        ) + "\\"

        self.disk_cache = None
        self.disk_cache_time = 0
        self.disk_cache_interval = 5

        self.setup_ui()
        self.start_monitoring()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):
        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            24, 22, 24, 22
        )

        main_layout.setSpacing(16)

        heading = QLabel("Performance History")
        heading.setObjectName("historyHeading")

        description = QLabel(
            "Monitor how your system resources change over time."
        )

        description.setObjectName("historyDescription")
        description.setWordWrap(True)

        main_layout.addWidget(heading)
        main_layout.addWidget(description)

        # CURRENT RESOURCE VALUES

        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(12)

        self.cpu_value = self.create_stat_card(
            "CPU USAGE",
            "#48DDF5"
        )

        self.ram_value = self.create_stat_card(
            "MEMORY USAGE",
            "#A78BFA"
        )

        self.disk_value = self.create_stat_card(
            "DISK USAGE",
            "#65E6B4"
        )

        stats_layout.addWidget(self.cpu_value[0])
        stats_layout.addWidget(self.ram_value[0])
        stats_layout.addWidget(self.disk_value[0])

        main_layout.addLayout(stats_layout)

        # PERFORMANCE GRAPHS

        graphs_layout = QHBoxLayout()
        graphs_layout.setSpacing(12)

        self.cpu_chart = UsageChart(
            "CPU HISTORY",
            "#48DDF5"
        )

        self.ram_chart = UsageChart(
            "MEMORY HISTORY",
            "#A78BFA"
        )

        self.disk_chart = UsageChart(
            "DISK HISTORY",
            "#65E6B4"
        )

        graphs_layout.addWidget(
            self.create_chart_card(self.cpu_chart)
        )

        graphs_layout.addWidget(
            self.create_chart_card(self.ram_chart)
        )

        graphs_layout.addWidget(
            self.create_chart_card(self.disk_chart)
        )

        main_layout.addLayout(graphs_layout, 1)

        # SESSION STATISTICS

        statistics_frame = QFrame()
        statistics_frame.setObjectName("historyStatistics")

        statistics_layout = QVBoxLayout(
            statistics_frame
        )

        statistics_layout.setContentsMargins(
            16, 12, 16, 12
        )

        statistics_title = QLabel(
            "SESSION STATISTICS"
        )

        statistics_title.setObjectName(
            "historySectionTitle"
        )

        self.statistics_label = QLabel(
            "Waiting for performance readings..."
        )

        self.statistics_label.setObjectName(
            "historyStatisticsText"
        )

        self.statistics_label.setWordWrap(True)

        statistics_layout.addWidget(statistics_title)
        statistics_layout.addWidget(self.statistics_label)

        main_layout.addWidget(statistics_frame)

        # CONTROLS

        controls_layout = QHBoxLayout()

        self.pause_button = QPushButton(
            "Pause Monitoring"
        )

        self.pause_button.setObjectName(
            "historyActionButton"
        )

        self.pause_button.clicked.connect(
            self.toggle_monitoring
        )

        self.refresh_button = QPushButton(
            "Update Now"
        )

        self.refresh_button.setObjectName(
            "historyActionButton"
        )

        self.refresh_button.clicked.connect(
            self.update_readings
        )

        self.clear_button = QPushButton(
            "Clear History"
        )

        self.clear_button.setObjectName(
            "historySecondaryButton"
        )

        self.clear_button.clicked.connect(
            self.clear_history
        )

        controls_layout.addWidget(self.pause_button)
        controls_layout.addWidget(self.refresh_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addStretch()

        main_layout.addLayout(controls_layout)

        # STATUS

        self.status_label = QLabel(
            "NOVUX PERFORMANCE MONITORING"
        )

        self.status_label.setObjectName(
            "historyStatus"
        )

        main_layout.addWidget(self.status_label)

    # ==========================================
    # STATISTIC CARDS
    # ==========================================

    def create_stat_card(self, title, color):
        frame = QFrame()
        frame.setObjectName("historyStatCard")

        layout = QVBoxLayout(frame)

        layout.setContentsMargins(
            14, 12, 14, 12
        )

        layout.setSpacing(6)

        title_label = QLabel(title)
        title_label.setObjectName("historyCardTitle")

        value_label = QLabel("--%")
        value_label.setObjectName("historyCardValue")
        value_label.setStyleSheet(
            f"color: {color};"
        )

        detail_label = QLabel(
            "Min: --  Avg: --  Max: --"
        )

        detail_label.setObjectName(
            "historyCardDetails"
        )

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addWidget(detail_label)

        return frame, value_label, detail_label

    # ==========================================
    # CHART CARDS
    # ==========================================

    def create_chart_card(self, chart):
        frame = QFrame()
        frame.setObjectName("historyChartCard")

        layout = QVBoxLayout(frame)

        layout.setContentsMargins(
            8, 8, 8, 8
        )

        layout.addWidget(chart)

        return frame

    # ==========================================
    # MONITORING TIMER
    # ==========================================

    def start_monitoring(self):
        psutil.cpu_percent(interval=None)

        self.timer = QTimer(self)
        self.timer.timeout.connect(
            self.update_readings
        )

        self.timer.start(1000)
        self.update_readings()

    # ==========================================
    # DISK CACHE
    # ==========================================

    def get_disk_usage(self):
        now = time.monotonic()

        if (
            self.disk_cache is None
            or now - self.disk_cache_time >= self.disk_cache_interval
        ):
            try:
                self.disk_cache = psutil.disk_usage(
                    self.disk_path
                )

                self.disk_cache_time = now

            except OSError:
                self.disk_cache = None

        return self.disk_cache

    # ==========================================
    # COLLECT PERFORMANCE DATA
    # ==========================================

    def update_readings(self):
        if self.paused:
            return

        try:
            cpu = psutil.cpu_percent(interval=None)
            memory = psutil.virtual_memory()
            disk = self.get_disk_usage()

            cpu_usage = round(
                max(0.0, min(100.0, cpu)), 1
            )

            ram_usage = round(
                max(0.0, min(100.0, memory.percent)), 1
            )

            if disk is None:
                raise OSError("Disk information is unavailable.")

            disk_usage = round(
                max(0.0, min(100.0, disk.percent)), 1
            )

            self.add_history(
                self.cpu_history,
                cpu_usage
            )

            self.add_history(
                self.ram_history,
                ram_usage
            )

            self.add_history(
                self.disk_history,
                disk_usage
            )

            self.cpu_chart.add_value(cpu_usage)
            self.ram_chart.add_value(ram_usage)
            self.disk_chart.add_value(disk_usage)

            self.update_stat_card(
                self.cpu_value,
                cpu_usage,
                self.cpu_history
            )

            self.update_stat_card(
                self.ram_value,
                ram_usage,
                self.ram_history
            )

            self.update_stat_card(
                self.disk_value,
                disk_usage,
                self.disk_history
            )

            self.update_statistics()

            timestamp = datetime.now().strftime(
                "%I:%M:%S %p"
            )

            self.status_label.setText(
                f"MONITORING ACTIVE  |  "
                f"LAST UPDATE: {timestamp}"
            )

        except (OSError, RuntimeError, AttributeError) as error:
            self.status_label.setText(
                f"MONITORING ERROR: {error}"
            )

    # ==========================================
    # STORE HISTORY
    # ==========================================

    def add_history(self, history, value):
        history.append(value)

    # ==========================================
    # UPDATE STATISTIC CARDS
    # ==========================================

    def update_stat_card(
        self,
        card,
        current_value,
        history
    ):
        _, value_label, detail_label = card

        if not history:
            return

        minimum = min(history)
        maximum = max(history)
        average = sum(history) / len(history)

        value_label.setText(
            f"{current_value:.1f}%"
        )

        detail_label.setText(
            f"Min: {minimum:.1f}%   "
            f"Avg: {average:.1f}%   "
            f"Max: {maximum:.1f}%"
        )

    # ==========================================
    # SESSION STATISTICS
    # ==========================================

    def update_statistics(self):
        readings = len(self.cpu_history)

        self.statistics_label.setText(
            f"Readings collected: {readings} / "
            f"{self.history_limit}\n"
            f"Monitoring interval: 1 second\n"
            f"Tracking period: "
            f"{readings} seconds of recent history"
        )

    # ==========================================
    # PAUSE / RESUME
    # ==========================================

    def toggle_monitoring(self):
        self.paused = not self.paused

        if self.paused:
            self.pause_button.setText(
                "Resume Monitoring"
            )

            self.status_label.setText(
                "MONITORING PAUSED"
            )

        else:
            self.pause_button.setText(
                "Pause Monitoring"
            )

            self.status_label.setText(
                "MONITORING RESUMED"
            )

            self.update_readings()

    # ==========================================
    # CLEAR HISTORY
    # ==========================================

    def clear_history(self):
        self.cpu_history.clear()
        self.ram_history.clear()
        self.disk_history.clear()

        self.cpu_chart.clear()
        self.ram_chart.clear()
        self.disk_chart.clear()

        self.cpu_value[1].setText("--%")
        self.ram_value[1].setText("--%")
        self.disk_value[1].setText("--%")

        self.cpu_value[2].setText(
            "Min: --  Avg: --  Max: --"
        )

        self.ram_value[2].setText(
            "Min: --  Avg: --  Max: --"
        )

        self.disk_value[2].setText(
            "Min: --  Avg: --  Max: --"
        )

        self.update_statistics()

        self.status_label.setText(
            "PERFORMANCE HISTORY CLEARED"
        )

    # ==========================================
    # CLEANUP
    # ==========================================

    def closeEvent(self, event):
        if hasattr(self, "timer"):
            self.timer.stop()

        super().closeEvent(event)
