import json
import platform
import subprocess

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QThread, Signal, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QLabel, QPushButton,
    QFrame, QListWidget, QMessageBox
)


class SecurityCheckWorker(QThread):

    completed = Signal(dict)

    def __init__(self, action):
        super().__init__()
        self.action = action

    def run(self):

        if self.action == "status":
            self.check_security_status()

        elif self.action == "scan":
            self.run_quick_scan()

    @staticmethod
    def execute_powershell(command, timeout=30):

        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-NonInteractive",
                "-ExecutionPolicy",
                "Bypass",
                "-Command",
                command
            ],
            capture_output=True,
            text=True,
            timeout=timeout,
            creationflags=getattr(
                subprocess,
                "CREATE_NO_WINDOW",
                0
            )
        )

        if result.returncode != 0:
            raise RuntimeError(
                result.stderr.strip()
                or result.stdout.strip()
                or "PowerShell command failed."
            )

        return result.stdout.strip()

    def check_security_status(self):

        if platform.system() != "Windows":
            self.completed.emit({
                "action": "status",
                "ok": False,
                "error": (
                    "Security checks are currently supported "
                    "on Windows only."
                )
            })
            return

        command = r"""
$ErrorActionPreference = 'SilentlyContinue'

$mp = $null
$firewall = @()
$updateService = 'Unknown'

try {
    $mp = Get-MpComputerStatus -ErrorAction Stop
} catch {}

try {
    $firewall = @(
        Get-NetFirewallProfile -ErrorAction Stop |
        Select-Object Name, Enabled
    )
} catch {}

try {
    $updateService = (
        Get-Service -Name 'wuauserv' -ErrorAction Stop
    ).Status.ToString()
} catch {}

$result = [PSCustomObject]@{
    defender_available = ($null -ne $mp)

    antivirus_enabled = if ($null -ne $mp) {
        [bool]$mp.AntivirusEnabled
    } else {
        $null
    }

    realtime_protection = if ($null -ne $mp) {
        [bool]$mp.RealTimeProtectionEnabled
    } else {
        $null
    }

    antispyware_enabled = if ($null -ne $mp) {
        [bool]$mp.AntispywareEnabled
    } else {
        $null
    }

    firewall_profiles = @($firewall)
    update_service = $updateService
}

$result | ConvertTo-Json -Depth 4 -Compress
"""

        try:
            output = self.execute_powershell(command)

            if not output:
                raise RuntimeError(
                    "Windows returned no security information."
                )

            data = json.loads(output)

            self.completed.emit({
                "action": "status",
                "ok": True,
                "data": data
            })

        except (
            OSError,
            subprocess.TimeoutExpired,
            json.JSONDecodeError,
            RuntimeError
        ) as error:

            self.completed.emit({
                "action": "status",
                "ok": False,
                "error": str(error)
            })

    def run_quick_scan(self):

        if platform.system() != "Windows":
            self.completed.emit({
                "action": "scan",
                "ok": False,
                "error": (
                    "Quick Scan is available on Windows only."
                )
            })
            return

        command = (
            "Start-MpScan -ScanType QuickScan "
            "-ErrorAction Stop; "
            "Write-Output 'Quick scan request submitted.'"
        )

        try:
            output = self.execute_powershell(
                command,
                timeout=120
            )

            self.completed.emit({
                "action": "scan",
                "ok": True,
                "message": (
                    output or "Quick scan request submitted."
                )
            })

        except (
            OSError,
            subprocess.TimeoutExpired,
            RuntimeError
        ) as error:

            self.completed.emit({
                "action": "scan",
                "ok": False,
                "error": str(error)
            })


class SecurityCenter(QWidget):

    def __init__(self, notification_manager=None):
        super().__init__()

        self.setObjectName("securityCenter")
        self.setWindowTitle("Novux Security Center")
        self.setMinimumSize(600, 420)

        self.notification_manager = notification_manager

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )

        self.data_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.history_file = (
            self.data_directory / "security_events.json"
        )

        self.history = []
        self.workers = []
        self.status_cards = {}

        self.load_history()
        self.setup_ui()
        self.refresh_security_status()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 22, 24, 22)
        main_layout.setSpacing(14)

        header = QHBoxLayout()
        header_text = QVBoxLayout()

        title = QLabel("Security Center")
        title.setObjectName("securityTitle")

        subtitle = QLabel(
            "Review Windows security information and protection status."
        )
        subtitle.setObjectName("securitySubtitle")
        subtitle.setWordWrap(True)

        header_text.addWidget(title)
        header_text.addWidget(subtitle)

        header.addLayout(header_text)
        header.addStretch()

        self.refresh_button = QPushButton("Refresh Status")
        self.refresh_button.clicked.connect(
            self.refresh_security_status
        )

        header.addWidget(self.refresh_button)
        main_layout.addLayout(header)

        section_title = QLabel("PROTECTION OVERVIEW")
        section_title.setObjectName("securitySectionTitle")
        main_layout.addWidget(section_title)

        cards_layout = QGridLayout()
        cards_layout.setSpacing(12)

        card_information = [
            ("defender", "Windows Defender"),
            ("realtime", "Real-time Protection"),
            ("firewall", "Windows Firewall"),
            ("updates", "Windows Update Service")
        ]

        for index, (key, label_text) in enumerate(
            card_information
        ):

            card = self.create_status_card(
                key,
                label_text
            )

            cards_layout.addWidget(
                card,
                index // 2,
                index % 2
            )

        main_layout.addLayout(cards_layout)

        details_title = QLabel("SECURITY DETAILS")
        details_title.setObjectName("securitySectionTitle")
        main_layout.addWidget(details_title)

        self.details_label = QLabel(
            "Checking Windows security information..."
        )
        self.details_label.setObjectName("securityDetails")
        self.details_label.setWordWrap(True)

        main_layout.addWidget(self.details_label)

        actions_title = QLabel("SECURITY ACTIONS")
        actions_title.setObjectName("securitySectionTitle")
        main_layout.addWidget(actions_title)

        actions_layout = QHBoxLayout()

        self.scan_button = QPushButton("Run Quick Scan")
        self.scan_button.clicked.connect(
            self.confirm_quick_scan
        )

        self.windows_security_button = QPushButton(
            "Open Windows Security"
        )
        self.windows_security_button.clicked.connect(
            self.open_windows_security
        )

        actions_layout.addWidget(self.scan_button)
        actions_layout.addWidget(
            self.windows_security_button
        )

        main_layout.addLayout(actions_layout)

        history_header = QHBoxLayout()

        history_title = QLabel("LOCAL ACTIVITY HISTORY")
        history_title.setObjectName("securitySectionTitle")

        self.clear_history_button = QPushButton(
            "Clear History"
        )
        self.clear_history_button.clicked.connect(
            self.clear_history
        )

        history_header.addWidget(history_title)
        history_header.addStretch()
        history_header.addWidget(self.clear_history_button)

        main_layout.addLayout(history_header)

        self.history_list = QListWidget()
        self.history_list.setObjectName("securityHistory")
        self.history_list.setMinimumHeight(100)

        main_layout.addWidget(
            self.history_list,
            1
        )

        self.status_label = QLabel(
            "Security Center ready."
        )
        self.status_label.setObjectName("securityStatus")

        main_layout.addWidget(self.status_label)

        self.populate_history()

    def create_status_card(self, key, title_text):

        card = QFrame()
        card.setObjectName("securityCard")

        layout = QVBoxLayout(card)
        layout.setContentsMargins(16, 13, 16, 13)
        layout.setSpacing(7)

        title = QLabel(title_text)
        title.setObjectName("securityCardTitle")

        value = QLabel("Checking...")
        value.setObjectName("securityCardValue")

        description = QLabel(
            "Waiting for status information"
        )
        description.setObjectName(
            "securityCardDescription"
        )
        description.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(value)
        layout.addWidget(description)

        self.status_cards[key] = {
            "value": value,
            "description": description
        }

        return card

    # ==========================================
    # SECURITY STATUS
    # ==========================================

    def set_card_status(
        self,
        key,
        value,
        description
    ):

        card = self.status_cards.get(key)

        if not card:
            return

        card["value"].setText(str(value))
        card["description"].setText(str(description))

    def refresh_security_status(self):

        if any(
            worker.isRunning()
            for worker in self.workers
        ):
            self.status_label.setText(
                "A security operation is already running."
            )
            return

        self.refresh_button.setEnabled(False)

        self.status_label.setText(
            "Checking Windows security status..."
        )

        worker = SecurityCheckWorker("status")

        worker.completed.connect(
            self.handle_worker_result
        )

        worker.finished.connect(
            lambda worker=worker:
            self.cleanup_worker(worker)
        )

        self.workers.append(worker)
        worker.start()

    def display_security_status(self, data):

        defender_available = data.get(
            "defender_available"
        )

        antivirus_enabled = data.get(
            "antivirus_enabled"
        )

        realtime_enabled = data.get(
            "realtime_protection"
        )

        if defender_available is True:

            if antivirus_enabled is True:
                defender_text = "Enabled"
            elif antivirus_enabled is False:
                defender_text = "Disabled"
            else:
                defender_text = "Unknown"

            defender_description = (
                "Microsoft Defender antivirus status"
            )

            if realtime_enabled is True:
                realtime_text = "Protected"
            elif realtime_enabled is False:
                realtime_text = "Disabled"
            else:
                realtime_text = "Unknown"

            realtime_description = (
                "Real-time protection status"
            )

        elif defender_available is False:

            defender_text = "Unavailable"
            defender_description = (
                "Defender status could not be retrieved"
            )

            realtime_text = "Unknown"
            realtime_description = (
                "Real-time protection information unavailable"
            )

        else:

            defender_text = "Unknown"
            defender_description = (
                "Defender status was not reported"
            )

            realtime_text = "Unknown"
            realtime_description = (
                "Real-time protection status was not reported"
            )

        self.set_card_status(
            "defender",
            defender_text,
            defender_description
        )

        self.set_card_status(
            "realtime",
            realtime_text,
            realtime_description
        )

        firewall_profiles = data.get(
            "firewall_profiles",
            []
        )

        if isinstance(firewall_profiles, dict):
            firewall_profiles = [firewall_profiles]

        firewall_profiles = [
            profile
            for profile in firewall_profiles
            if isinstance(profile, dict)
        ]

        if firewall_profiles:

            enabled_profiles = [
                profile
                for profile in firewall_profiles
                if profile.get("Enabled") is True
            ]

            firewall_enabled = (
                len(enabled_profiles)
                == len(firewall_profiles)
            )

            firewall_text = (
                "Enabled"
                if firewall_enabled
                else "Check Required"
            )

            profile_details = ", ".join(
                str(profile.get("Name", "Unknown"))
                + ": "
                + (
                    "On"
                    if profile.get("Enabled") is True
                    else "Off"
                )
                for profile in firewall_profiles
            )

            firewall_description = profile_details

        else:

            firewall_text = "Unknown"
            firewall_description = (
                "Firewall profile information unavailable"
            )

        self.set_card_status(
            "firewall",
            firewall_text,
            firewall_description
        )

        update_service = str(
            data.get("update_service", "Unknown")
        )

        self.set_card_status(
            "updates",
            update_service,
            "Windows Update service state"
        )

        details = [
            f"Microsoft Defender antivirus: {defender_text}",
            f"Real-time protection: {realtime_text}",
            f"Firewall profiles: {firewall_description}",
            f"Windows Update service: {update_service}",
            "",
            "Note: These are status checks, not a complete security audit."
        ]

        self.details_label.setText(
            "\n".join(details)
        )

        self.status_label.setText(
            "Security information updated."
        )

        self.add_history_event(
            "Security status refreshed",
            "Windows security information was checked."
        )

    # ==========================================
    # QUICK SCAN
    # ==========================================

    def confirm_quick_scan(self):

        answer = QMessageBox.question(
            self,
            "Run Quick Scan",
            "Request a Microsoft Defender Quick Scan?\n\n"
            "Windows may require additional permissions.",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.start_quick_scan()

    def start_quick_scan(self):

        if any(
            worker.isRunning()
            for worker in self.workers
        ):
            QMessageBox.information(
                self,
                "Security Center",
                "A security operation is already running."
            )
            return

        self.scan_button.setEnabled(False)

        self.status_label.setText(
            "Submitting Microsoft Defender Quick Scan request..."
        )

        self.add_history_event(
            "Quick Scan requested",
            "A Microsoft Defender Quick Scan was requested."
        )

        worker = SecurityCheckWorker("scan")

        worker.completed.connect(
            self.handle_worker_result
        )

        worker.finished.connect(
            lambda worker=worker:
            self.cleanup_worker(worker)
        )

        self.workers.append(worker)
        worker.start()

    # ==========================================
    # WINDOWS SECURITY
    # ==========================================

    def open_windows_security(self):

        opened = QDesktopServices.openUrl(
            QUrl("windowsdefender:")
        )

        if opened:

            self.add_history_event(
                "Windows Security opened",
                "The Windows Security application was opened."
            )

        else:

            QMessageBox.warning(
                self,
                "Unable to Open",
                "Windows Security could not be opened."
            )

    # ==========================================
    # WORKER RESULTS
    # ==========================================

    def handle_worker_result(self, result):

        action = result.get("action")

        if not result.get("ok"):

            error = result.get(
                "error",
                "An unknown error occurred."
            )

            self.status_label.setText(
                "Operation could not be completed."
            )

            self.add_history_event(
                "Security operation failed",
                error
            )

            if action == "status":

                for key in self.status_cards:

                    self.set_card_status(
                        key,
                        "Unavailable",
                        "Could not retrieve status"
                    )

                self.details_label.setText(error)

            elif action == "scan":

                QMessageBox.warning(
                    self,
                    "Quick Scan Failed",
                    error
                )

            return

        if action == "status":

            self.display_security_status(
                result.get("data", {})
            )

        elif action == "scan":

            message = result.get(
                "message",
                "Quick scan request submitted."
            )

            self.status_label.setText(message)

            self.add_history_event(
                "Quick Scan submitted",
                message
            )

            if self.notification_manager is not None:

                try:
                    self.notification_manager.add_notification(
                        "Security Scan",
                        "Microsoft Defender Quick Scan request submitted.",
                        application="Security Center",
                        category="Security"
                    )
                except Exception as error:
                    print(
                        f"Security notification error: {error}"
                    )

            QMessageBox.information(
                self,
                "Quick Scan",
                message
            )

    def cleanup_worker(self, worker):

        if worker in self.workers:
            self.workers.remove(worker)

        running = any(
            item.isRunning()
            for item in self.workers
        )

        if not running:
            self.refresh_button.setEnabled(True)
            self.scan_button.setEnabled(True)

        worker.deleteLater()

    # ==========================================
    # LOCAL ACTIVITY HISTORY
    # ==========================================

    def load_history(self):

        if not self.history_file.exists():
            self.history = []
            return

        try:
            with self.history_file.open(
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            self.history = (
                data[:100]
                if isinstance(data, list)
                else []
            )

        except (
            OSError,
            json.JSONDecodeError
        ):
            self.history = []

    def save_history(self):

        temporary_file = self.history_file.with_suffix(
            ".tmp"
        )

        try:
            with temporary_file.open(
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.history[:100],
                    file,
                    indent=4
                )

                file.flush()

            temporary_file.replace(
                self.history_file
            )

        except OSError as error:

            print(
                f"Security history storage error: {error}"
            )

            try:
                if temporary_file.exists():
                    temporary_file.unlink()
            except OSError:
                pass

    def add_history_event(self, title, description):

        event = {
            "timestamp": datetime.now().isoformat(
                timespec="seconds"
            ),
            "title": str(title),
            "description": str(description)
        }

        self.history.insert(0, event)
        self.history = self.history[:100]

        self.save_history()
        self.populate_history()

    def populate_history(self):

        self.history_list.clear()

        if not self.history:

            self.history_list.addItem(
                "No local Security Center activity yet."
            )

            return

        for event in self.history:

            timestamp = event.get(
                "timestamp",
                "Unknown time"
            )

            title = event.get(
                "title",
                "Security event"
            )

            description = event.get(
                "description",
                ""
            )

            self.history_list.addItem(
                f"{timestamp}  |  {title}\n"
                f"    {description}"
            )

    def clear_history(self):

        if not self.history:
            return

        answer = QMessageBox.question(
            self,
            "Clear History",
            "Clear the local Security Center activity history?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.history.clear()

        self.save_history()
        self.populate_history()

        self.status_label.setText(
            "Local activity history cleared."
        )

    # ==========================================
    # CLOSE EVENT
    # ==========================================

    def closeEvent(self, event):

        for worker in self.workers:

            if worker.isRunning():
                worker.wait()

        super().closeEvent(event)
