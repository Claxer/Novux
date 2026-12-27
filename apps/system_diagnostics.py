import os
import platform
import socket
import time

from datetime import datetime

try:
    import psutil
except ImportError:
    psutil = None

from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QFrame,
    QProgressBar,
    QScrollArea,
    QSizePolicy,
)


class DiagnosticWorker(QThread):

    progress_changed = Signal(str)
    diagnostics_finished = Signal(object)

    def run(self):
        results = []

        checks = [
            ("Processor", self.check_cpu),
            ("Memory", self.check_memory),
            ("Storage", self.check_storage),
            ("Network", self.check_network),
            ("Operating System", self.check_system),
            ("Processes", self.check_processes),
        ]

        for name, check in checks:
            self.progress_changed.emit(
                f"Checking {name.lower()}..."
            )

            try:
                result = check()
            except Exception as error:
                result = {
                    "name": name,
                    "status": "Unavailable",
                    "details": str(error),
                }

            results.append(result)

        self.diagnostics_finished.emit(results)

    def check_cpu(self):
        if psutil is None:
            return {
                "name": "Processor",
                "status": "Unavailable",
                "details": "Install psutil to inspect CPU usage.",
            }

        cpu_percent = psutil.cpu_percent(interval=0.5)
        logical_cores = psutil.cpu_count(logical=True) or 0
        physical_cores = psutil.cpu_count(logical=False) or 0
        processor = platform.processor() or "Unknown processor"

        if cpu_percent >= 95:
            status = "Warning"
        else:
            status = "Healthy"

        return {
            "name": "Processor",
            "status": status,
            "details": (
                f"{processor}\n"
                f"Current usage: {cpu_percent:.1f}%\n"
                f"Physical cores: {physical_cores}\n"
                f"Logical cores: {logical_cores}"
            ),
        }

    def check_memory(self):
        if psutil is None:
            return {
                "name": "Memory",
                "status": "Unavailable",
                "details": "Install psutil to inspect memory usage.",
            }

        memory = psutil.virtual_memory()

        if memory.percent >= 95:
            status = "Warning"
        else:
            status = "Healthy"

        return {
            "name": "Memory",
            "status": status,
            "details": (
                f"Usage: {memory.percent:.1f}%\n"
                f"Total: {self.format_bytes(memory.total)}\n"
                f"Available: {self.format_bytes(memory.available)}"
            ),
        }

    def check_storage(self):
        if psutil is None:
            return {
                "name": "Storage",
                "status": "Unavailable",
                "details": "Install psutil to inspect storage.",
            }

        checked = []
        warnings = []

        if os.name == "nt":
            drives = []

            for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                path = f"{letter}:\\"

                if os.path.exists(path):
                    drives.append(path)

        else:
            drives = [os.path.abspath(os.sep)]

        for drive in drives:
            try:
                usage = psutil.disk_usage(drive)

                checked.append(
                    f"{drive}  "
                    f"{usage.percent:.1f}% used  "
                    f"({self.format_bytes(usage.free)} free)"
                )

                if usage.percent >= 95:
                    warnings.append(drive)

            except (OSError, PermissionError):
                continue

        if not checked:
            return {
                "name": "Storage",
                "status": "Unavailable",
                "details": "No accessible drives could be inspected.",
            }

        status = "Warning" if warnings else "Healthy"

        details = "\n".join(checked)

        if warnings:
            details += (
                "\n\nLow storage warning: "
                + ", ".join(warnings)
            )

        return {
            "name": "Storage",
            "status": status,
            "details": details,
        }

    def check_network(self):
        try:
            hostname = socket.gethostname()

            addresses = socket.getaddrinfo(
                hostname,
                None,
                socket.AF_INET,
            )

            local_addresses = sorted({
                item[4][0]
                for item in addresses
                if not item[4][0].startswith("127.")
            })

            if not local_addresses:
                return {
                    "name": "Network",
                    "status": "Warning",
                    "details": (
                        "No active local IPv4 address was found."
                    ),
                }

            connection = socket.create_connection(
                ("1.1.1.1", 443),
                timeout=2,
            )

            connection.close()

            return {
                "name": "Network",
                "status": "Healthy",
                "details": (
                    f"Hostname: {hostname}\n"
                    f"Local IPv4: {', '.join(local_addresses)}\n"
                    "External connectivity: Available"
                ),
            }

        except OSError as error:
            return {
                "name": "Network",
                "status": "Warning",
                "details": (
                    "Network connectivity could not be confirmed.\n"
                    f"Details: {error}"
                ),
            }

    def check_system(self):
        boot_time = None
        uptime_text = "Unavailable"

        if psutil is not None:
            try:
                boot_time = psutil.boot_time()
                elapsed = max(0, time.time() - boot_time)

                days = int(elapsed // 86400)
                hours = int((elapsed % 86400) // 3600)
                minutes = int((elapsed % 3600) // 60)

                uptime_text = (
                    f"{days} days, {hours} hours, {minutes} minutes"
                )

            except (OSError, ValueError):
                pass

        details = (
            f"Operating system: {platform.system()}\n"
            f"Version: {platform.version()}\n"
            f"Release: {platform.release()}\n"
            f"Architecture: {platform.machine()}\n"
            f"Python: {platform.python_version()}\n"
            f"Uptime: {uptime_text}"
        )

        return {
            "name": "Operating System",
            "status": "Healthy",
            "details": details,
        }

    def check_processes(self):
        if psutil is None:
            return {
                "name": "Processes",
                "status": "Unavailable",
                "details": "Install psutil to inspect processes.",
            }

        try:
            process_count = len(psutil.pids())

            return {
                "name": "Processes",
                "status": "Healthy",
                "details": (
                    f"Running processes: {process_count}\n"
                    "Process enumeration completed successfully."
                ),
            }

        except (OSError, psutil.Error) as error:
            return {
                "name": "Processes",
                "status": "Warning",
                "details": str(error),
            }

    @staticmethod
    def format_bytes(value):
        size = float(value)

        for unit in ("B", "KB", "MB", "GB", "TB"):
            if size < 1024:
                return f"{size:.2f} {unit}"

            size /= 1024

        return f"{size:.2f} PB"


class DiagnosticCard(QFrame):

    def __init__(self, name):
        super().__init__()

        self.setObjectName("diagnosticsCard")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(17, 15, 17, 15)
        layout.setSpacing(9)

        self.name_label = QLabel(name.upper())
        self.name_label.setObjectName("diagnosticsCardTitle")

        self.status_label = QLabel("NOT CHECKED")
        self.status_label.setObjectName("diagnosticsCardStatus")

        self.details_label = QLabel(
            "Waiting for diagnostic results..."
        )
        self.details_label.setObjectName("diagnosticsCardDetails")
        self.details_label.setWordWrap(True)
        self.details_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        self.details_label.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred,
        )

        layout.addWidget(self.name_label)
        layout.addWidget(self.status_label)
        layout.addWidget(self.details_label)
        layout.addStretch()

    def update_result(self, result):
        status = result["status"]

        self.status_label.setText(status.upper())
        self.details_label.setText(result["details"])

        self.setProperty("diagnosticStatus", status.lower())
        self.status_label.setProperty(
            "diagnosticStatus",
            status.lower(),
        )

        self.style().unpolish(self)
        self.style().polish(self)

        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)


class SystemDiagnostics(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("systemDiagnostics")

        self.worker = None
        self.diagnostic_cards = {}

        self.setup_ui()
        self.run_diagnostics()

    def setup_ui(self):
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(24, 22, 24, 22)
        root_layout.setSpacing(15)

        header_layout = QHBoxLayout()

        heading_layout = QVBoxLayout()
        heading_layout.setSpacing(5)

        title = QLabel("System Diagnostics")
        title.setObjectName("diagnosticsTitle")

        subtitle = QLabel(
            "Inspect your computer and review system health."
        )
        subtitle.setObjectName("diagnosticsSubtitle")

        heading_layout.addWidget(title)
        heading_layout.addWidget(subtitle)

        header_layout.addLayout(heading_layout)
        header_layout.addStretch()

        self.run_button = QPushButton("Run Diagnostics")
        self.run_button.setObjectName("diagnosticsRunButton")
        self.run_button.clicked.connect(self.run_diagnostics)

        header_layout.addWidget(self.run_button)

        root_layout.addLayout(header_layout)

        summary_card = QFrame()
        summary_card.setObjectName("diagnosticsSummary")

        summary_layout = QHBoxLayout(summary_card)
        summary_layout.setContentsMargins(18, 15, 18, 15)

        summary_text_layout = QVBoxLayout()
        summary_text_layout.setSpacing(5)

        summary_heading = QLabel("DIAGNOSTIC OVERVIEW")
        summary_heading.setObjectName("diagnosticsSectionTitle")

        self.summary_label = QLabel("Waiting for diagnostics")
        self.summary_label.setObjectName("diagnosticsSummaryValue")

        self.summary_description = QLabel(
            "Run a diagnostic check to inspect your system."
        )
        self.summary_description.setObjectName(
            "diagnosticsSummaryDescription"
        )
        self.summary_description.setWordWrap(True)

        summary_text_layout.addWidget(summary_heading)
        summary_text_layout.addWidget(self.summary_label)
        summary_text_layout.addWidget(self.summary_description)

        summary_layout.addLayout(summary_text_layout)
        summary_layout.addStretch()

        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("diagnosticsProgress")
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setFixedWidth(150)
        self.progress_bar.hide()

        summary_layout.addWidget(self.progress_bar)

        root_layout.addWidget(summary_card)

        section = QLabel("DIAGNOSTIC CHECKS")
        section.setObjectName("diagnosticsSectionTitle")

        root_layout.addWidget(section)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setObjectName("diagnosticsScroll")

        container = QWidget()
        grid = QGridLayout(container)
        grid.setContentsMargins(2, 2, 8, 2)
        grid.setSpacing(12)

        names = [
            "Processor",
            "Memory",
            "Storage",
            "Network",
            "Operating System",
            "Processes",
        ]

        for index, name in enumerate(names):
            card = DiagnosticCard(name)

            self.diagnostic_cards[name] = card

            grid.addWidget(
                card,
                index // 2,
                index % 2,
            )

        scroll.setWidget(container)
        root_layout.addWidget(scroll, 1)

        footer_layout = QHBoxLayout()

        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("diagnosticsStatus")

        self.last_check_label = QLabel("Last check: Not yet run")
        self.last_check_label.setObjectName("diagnosticsLastCheck")

        footer_layout.addWidget(self.status_label)
        footer_layout.addStretch()
        footer_layout.addWidget(self.last_check_label)

        root_layout.addLayout(footer_layout)

    def run_diagnostics(self):
        if self.worker is not None and self.worker.isRunning():
            return

        self.run_button.setEnabled(False)
        self.progress_bar.show()

        self.summary_label.setText("CHECKING SYSTEM")
        self.summary_description.setText(
            "Novux is inspecting your computer..."
        )

        self.status_label.setText("Diagnostics in progress...")

        for card in self.diagnostic_cards.values():
            card.status_label.setText("CHECKING")

        self.worker = DiagnosticWorker(self)

        self.worker.progress_changed.connect(
            self.update_progress
        )

        self.worker.diagnostics_finished.connect(
            self.display_results
        )

        self.worker.finished.connect(
            self.worker_finished
        )

        self.worker.start()

    def update_progress(self, message):
        self.status_label.setText(message)

    def display_results(self, results):
        counts = {
            "Healthy": 0,
            "Warning": 0,
            "Error": 0,
            "Unavailable": 0,
        }

        for result in results:
            name = result["name"]
            status = result["status"]

            if name in self.diagnostic_cards:
                self.diagnostic_cards[name].update_result(result)

            if status in counts:
                counts[status] += 1

        if counts["Error"] > 0:
            summary = "ISSUES DETECTED"
        elif counts["Warning"] > 0:
            summary = "ATTENTION REQUIRED"
        elif counts["Unavailable"] == len(results):
            summary = "CHECKS UNAVAILABLE"
        else:
            summary = "SYSTEM CHECK COMPLETE"

        self.summary_label.setText(summary)

        self.summary_description.setText(
            f"{counts['Healthy']} healthy  |  "
            f"{counts['Warning']} warnings  |  "
            f"{counts['Error']} errors  |  "
            f"{counts['Unavailable']} unavailable"
        )

        self.status_label.setText(
            "Diagnostic checks completed."
        )

        self.last_check_label.setText(
            "Last check: "
            + datetime.now().strftime("%I:%M:%S %p")
        )

    def worker_finished(self):
        self.run_button.setEnabled(True)
        self.progress_bar.hide()

    def closeEvent(self, event):
        if self.worker is not None and self.worker.isRunning():
            self.worker.wait()

        super().closeEvent(event)
