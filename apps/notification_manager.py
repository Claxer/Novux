import json
import uuid

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QObject, Signal


class NotificationManager(QObject):

    notification_added = Signal(object)
    notifications_changed = Signal()

    def __init__(self, settings_manager=None):
        super().__init__()

        self.settings_manager = settings_manager

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )

        self.data_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.storage_file = (
            self.data_directory / "notifications.json"
        )

        self.notifications = []

        self.load_notifications()

    # ==========================================
    # NOTIFICATION SETTINGS
    # ==========================================

    def notifications_enabled(self):

        if self.settings_manager is None:
            return True

        return self.settings_manager.get_setting(
            "system",
            "notifications_enabled",
            True
        )

    # ==========================================
    # LOAD NOTIFICATIONS
    # ==========================================

    def load_notifications(self):

        if not self.storage_file.exists():
            self.notifications = []
            return

        try:
            with open(
                self.storage_file,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

                if isinstance(data, list):
                    self.notifications = data
                else:
                    self.notifications = []

        except (OSError, json.JSONDecodeError):
            self.notifications = []

    # ==========================================
    # SAVE NOTIFICATIONS
    # ==========================================

    def save_notifications(self):

        try:
            with open(
                self.storage_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.notifications,
                    file,
                    indent=4
                )

        except OSError as error:
            print(
                f"Notification storage error: {error}"
            )

    # ==========================================
    # CREATE NOTIFICATION
    # ==========================================

    def add_notification(
        self,
        title,
        message,
        application="Novux",
        category="System"
    ):

        if not self.notifications_enabled():
            return None

        notification = {
            "id": str(uuid.uuid4()),
            "title": str(title),
            "message": str(message),
            "application": str(application),
            "category": str(category),
            "timestamp": datetime.now().isoformat(
                timespec="seconds"
            ),
            "read": False
        }

        self.notifications.insert(
            0,
            notification
        )

        # Keep the most recent 100 notifications.
        self.notifications = self.notifications[:100]

        self.save_notifications()

        self.notification_added.emit(
            notification
        )

        self.notifications_changed.emit()

        return notification

    # ==========================================
    # RETRIEVE NOTIFICATIONS
    # ==========================================

    def get_notifications(self):

        return list(self.notifications)

    def get_unread_count(self):

        return sum(
            1
            for notification in self.notifications
            if not notification.get("read", False)
        )

    # ==========================================
    # MARK AS READ
    # ==========================================

    def mark_as_read(self, notification_id):

        for notification in self.notifications:

            if notification.get("id") == notification_id:

                notification["read"] = True

                self.save_notifications()
                self.notifications_changed.emit()

                return True

        return False

    def mark_all_as_read(self):

        for notification in self.notifications:
            notification["read"] = True

        self.save_notifications()
        self.notifications_changed.emit()

    # ==========================================
    # REMOVE NOTIFICATIONS
    # ==========================================

    def remove_notification(self, notification_id):

        original_count = len(self.notifications)

        self.notifications = [
            notification
            for notification in self.notifications
            if notification.get("id") != notification_id
        ]

        if len(self.notifications) != original_count:

            self.save_notifications()
            self.notifications_changed.emit()

            return True

        return False

    def clear_notifications(self):

        self.notifications.clear()

        self.save_notifications()
        self.notifications_changed.emit()
