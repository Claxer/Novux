import os
from datetime import datetime, timedelta

try:
    import psutil
except ImportError:
    psutil = None

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QFrame, QProgressBar,
    QCheckBox, QSpinBox
)


class ResourceAlerts(QWidget):

    def __init__(self, settings_manager, notification_manager):
        super().__init__()

        self.settings_manager = settings_manager
        self.notification_manager = notification_manager
        self.last_alerts = {}
        self.alert_cooldown = timedelta(minutes=5)

        self.setObjectName("resourceAlerts")
        self.setWindowTitle("System Resource Alerts")
        self.setMinimumSize(620, 480)

        self.setup_ui()
        self.load_settings()
        self.setup_timer()
        self.update_resources()

    def setup_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 22, 24, 22)
        root.setSpacing(16)

        header = QHBoxLayout()
        heading_layout = QVBoxLayout()

        title = QLabel("System Resource Alerts")
        title.setObjectName("resourceAlertsTitle")

        subtitle = QLabel(
            "Monitor system usage and receive warnings when resource "
            "consumption reaches your configured limits."
        )
        subtitle.setObjectName("resourceAlertsSubtitle")
        subtitle.setWordWrap(True)

        heading_layout.addWidget(title)
        heading_layout.addWidget(subtitle)
        header.addLayout(heading_layout, 1)

        self.refresh_button = QPushButton("Refresh")
        self.refresh_button.setObjectName("resourceAlertsButton")
        self.refresh_button.clicked.connect(self.update_resources)
        header.addWidget(self.refresh_button)

        root.addLayout(header)

        section = QLabel("LIVE RESOURCE USAGE")
        section.setObjectName("sectionTitle")
        root.addWidget(section)

        grid = QGridLayout()
        grid.setSpacing(12)

        self.resource_cards = {}

        definitions = [
            ("cpu", "CPU Usage"),
            ("memory", "Memory Usage"),
            ("disk", "System Disk Usage"),
        ]

        for index, (key, label) in enumerate(definitions):
            card, value_label, bar, status_label = (
                self.create_resource_card(label)
            )

            self.resource_cards[key] = {
                "card": card,
                "value": value_label,
                "bar": bar,
                "status": status_label,
            }

            grid.addWidget(card, index // 2, index % 2)

        root.addLayout(grid)

        settings_title = QLabel("ALERT SETTINGS")
        settings_title.setObjectName("sectionTitle")
        root.addWidget(settings_title)

        settings_card = QFrame()
        settings_card.setObjectName("resourceAlertsSettings")

        settings_layout = QVBoxLayout(settings_card)
        settings_layout.setContentsMargins(16, 14, 16, 14)
        settings_layout.setSpacing(12)

        self.enabled_checkbox = QCheckBox(
            "Enable automatic resource notifications"
        )
        self.enabled_checkbox.setObjectName(
            "resourceAlertsCheckbox"
        )
        self.enabled_checkbox.stateChanged.connect(
            self.save_settings
        )

        settings_layout.addWidget(self.enabled_checkbox)

        self.threshold_inputs = {}
        threshold_grid = QGridLayout()

        defaults = {
            "cpu": 85,
            "memory": 85,
            "disk": 90,
        }

        labels = {
            "cpu": "CPU Usage warning threshold",
            "memory": "Memory Usage warning threshold",
            "disk": "Disk Usage warning threshold",
        }

        for row, key in enumerate(defaults):
            label = QLabel(labels[key])
            label.setObjectName("resourceAlertsSettingLabel")

            spin = QSpinBox()
            spin.setRange(10, 100)
            spin.setSuffix("%")
            spin.setSingleStep(5)
            spin.setObjectName("resourceAlertsThreshold")
            spin.valueChanged.connect(self.save_settings)

            self.threshold_inputs[key] = spin

            threshold_grid.addWidget(label, row, 0)
            threshold_grid.addWidget(spin, row, 1)

        settings_layout.addLayout(threshold_grid)
        root.addWidget(settings_card)

        self.status_label = QLabel("Monitoring is ready.")
        self.status_label.setObjectName("resourceAlertsStatus")
        root.addWidget(self.status_label)

        if psutil is None:
            self.status_label.setText(
                "psutil is not installed. Run: pip install psutil"
            )
            self.refresh_button.setEnabled(False)
            self.enabled_checkbox.setEnabled(False)

            for spin in self.threshold_inputs.values():
                spin.setEnabled(False)

        root.addStretch()

    def create_resource_card(self, heading):
        card = QFrame()
        card.setObjectName("resourceAlertsCard")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(9)

        heading_label = QLabel(heading.upper())
        heading_label.setObjectName(
            "resourceAlertsCardHeading"
        )

        value_label = QLabel("--%")
        value_label.setObjectName("resourceAlertsValue")

        bar = QProgressBar()
        bar.setRange(0, 100)
        bar.setValue(0)
        bar.setTextVisible(False)
        bar.setObjectName("resourceAlertsProgress")

        status_label = QLabel("Waiting for readings")
        status_label.setObjectName(
            "resourceAlertsMetricStatus"
        )

        layout.addWidget(heading_label)
        layout.addWidget(value_label)
        layout.addWidget(bar)
        layout.addWidget(status_label)

        return card, value_label, bar, status_label

    def setup_timer(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_resources)
        self.timer.start(2000)

    def get_setting(self, key, default):
        return self.settings_manager.get_setting(
            "system", key, default
        )

    def set_setting(self, key, value):
        self.settings_manager.set_setting(
            "system", key, value
        )

    def load_settings(self):
        enabled = self.get_setting(
            "resource_alerts_enabled", True
        )

        self.enabled_checkbox.blockSignals(True)
        self.enabled_checkbox.setChecked(bool(enabled))
        self.enabled_checkbox.blockSignals(False)

        defaults = {
            "cpu": 85,
            "memory": 85,
            "disk": 90,
        }

        for key, spin in self.threshold_inputs.items():
            value = self.get_setting(
                f"resource_alert_{key}_threshold",
                defaults[key]
            )

            spin.blockSignals(True)
            spin.setValue(int(value))
            spin.blockSignals(False)

    def save_settings(self, *args):
        self.set_setting(
            "resource_alerts_enabled",
            self.enabled_checkbox.isChecked()
        )

        for key, spin in self.threshold_inputs.items():
            self.set_setting(
                f"resource_alert_{key}_threshold",
                spin.value()
            )

        if self.enabled_checkbox.isChecked():
            self.status_label.setText(
                "Automatic resource notifications are enabled."
            )
        else:
            self.status_label.setText(
                "Monitoring is active; automatic notifications are disabled."
            )

    def collect_usage(self):
        if psutil is None:
            return {}

        disk_path = os.path.abspath(os.sep)

        return {
            "cpu": float(psutil.cpu_percent(interval=None)),
            "memory": float(psutil.virtual_memory().percent),
            "disk": float(
                psutil.disk_usage(disk_path).percent
            ),
        }

    def update_resources(self):
        if psutil is None:
            return

        try:
            usage = self.collect_usage()
        except (OSError, RuntimeError, PermissionError) as error:
            self.status_label.setText(
                f"Unable to read system resources: {error}"
            )
            return

        for key, value in usage.items():
            widgets = self.resource_cards[key]
            threshold = self.threshold_inputs[key].value()

            widgets["value"].setText(f"{value:.1f}%")
            widgets["bar"].setValue(
                max(0, min(100, int(value)))
            )

            if value >= threshold:
                widgets["status"].setText(
                    f"Warning: above {threshold}% threshold"
                )
                level = "warning"

            elif value >= threshold * 0.8:
                widgets["status"].setText(
                    "Usage is approaching the limit"
                )
                level = "caution"

            else:
                widgets["status"].setText(
                    "Operating normally"
                )
                level = "normal"

            widgets["status"].setProperty(
                "alertLevel", level
            )
            widgets["status"].style().unpolish(
                widgets["status"]
            )
            widgets["status"].style().polish(
                widgets["status"]
            )

            self.check_alert(key, value, threshold)

        self.status_label.setText(
            f"Last updated: {datetime.now().strftime('%I:%M:%S %p')}"
        )

    def check_alert(self, key, value, threshold):
        if not self.enabled_checkbox.isChecked():
            return

        if value < threshold:
            self.last_alerts.pop(key, None)
            return

        now = datetime.now()
        previous = self.last_alerts.get(key)

        if (
            previous
            and now - previous < self.alert_cooldown
        ):
            return

        labels = {
            "cpu": "CPU usage",
            "memory": "Memory usage",
            "disk": "System disk usage",
        }

        self.notification_manager.add_notification(
            title=f"{labels[key]} is high",
            message=(
                f"{labels[key]} has reached {value:.1f}%, "
                f"which is at or above your {threshold}% "
                "warning threshold."
            ),
            application="Resource Alerts",
            category="System",
        )

        self.last_alerts[key] = now
