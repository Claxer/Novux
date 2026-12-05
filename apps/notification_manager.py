import json
import uuid

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QObject, Signal


class NotificationManager(QObject):

    notification_added = Signal(object)
    notifications_changed = Signal()

    MAX_NOTIFICATIONS = 100

    CATEGORIES = [
        "System",
        "Applications",
        "Security",
        "Updates"
    ]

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

            if not isinstance(data, list):
                self.notifications = []
                return

            valid_notifications = []

            for notification in data:

                if not isinstance(notification, dict):
                    continue

                if not notification.get("id"):
                    continue

                notification.setdefault(
                    "title",
                    "Notification"
                )

                notification.setdefault(
                    "message",
                    ""
                )

                notification.setdefault(
                    "application",
                    "Novux"
                )

                notification.setdefault(
                    "category",
                    "System"
                )

                notification.setdefault(
                    "timestamp",
                    datetime.now().isoformat(
                        timespec="seconds"
                    )
                )

                notification.setdefault(
                    "read",
                    False
                )

                valid_notifications.append(notification)

            self.notifications = valid_notifications[
                :self.MAX_NOTIFICATIONS
            ]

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

        category = str(category)

        if category not in self.CATEGORIES:
            category = "System"

        notification = {
            "id": str(uuid.uuid4()),
            "title": str(title),
            "message": str(message),
            "application": str(application),
            "category": category,
            "timestamp": datetime.now().isoformat(
                timespec="seconds"
            ),
            "read": False
        }

        self.notifications.insert(
            0,
            notification
        )

        self.notifications = self.notifications[
            :self.MAX_NOTIFICATIONS
        ]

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

    def get_latest_notifications(self, limit=10):

        limit = max(0, int(limit))

        return list(
            self.notifications[:limit]
        )

    def get_notifications_by_category(self, category):

        if category == "All":
            return self.get_notifications()

        return [
            notification
            for notification in self.notifications
            if notification.get("category") == category
        ]

    def search_notifications(self, query):

        query = str(query).strip().lower()

        if not query:
            return self.get_notifications()

        results = []

        for notification in self.notifications:

            searchable_text = " ".join([
                str(notification.get("title", "")),
                str(notification.get("message", "")),
                str(notification.get("application", "")),
                str(notification.get("category", ""))
            ]).lower()

            if query in searchable_text:
                results.append(notification)

        return results

    def get_unread_count(self):

        return sum(
            1
            for notification in self.notifications
            if not notification.get("read", False)
        )

    def get_category_counts(self):

        counts = {
            "All": len(self.notifications),
            "Unread": self.get_unread_count()
        }

        for category in self.CATEGORIES:

            counts[category] = sum(
                1
                for notification in self.notifications
                if notification.get("category") == category
            )

        return counts

    # ==========================================
    # MARK AS READ / UNREAD
    # ==========================================

    def mark_as_read(self, notification_id):

        for notification in self.notifications:

            if notification.get("id") == notification_id:

                if notification.get("read", False):
                    return True

                notification["read"] = True

                self.save_notifications()
                self.notifications_changed.emit()

                return True

        return False

    def mark_as_unread(self, notification_id):

        for notification in self.notifications:

            if notification.get("id") == notification_id:

                if not notification.get("read", False):
                    return True

                notification["read"] = False

                self.save_notifications()
                self.notifications_changed.emit()

                return True

        return False

    def mark_all_as_read(self):

        changed = False

        for notification in self.notifications:

            if not notification.get("read", False):
                notification["read"] = True
                changed = True

        if changed:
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

        if not self.notifications:
            return

        self.notifications.clear()

        self.save_notifications()
        self.notifications_changed.emit()

    def clear_notifications_by_category(self, category):

        original_count = len(self.notifications)

        self.notifications = [
            notification
            for notification in self.notifications
            if notification.get("category") != category
        ]

        if len(self.notifications) != original_count:

            self.save_notifications()
            self.notifications_changed.emit()
