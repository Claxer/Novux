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
        self.data_directory.mkdir(parents=True, exist_ok=True)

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

        try:
            return bool(
                self.settings_manager.get_setting(
                    "system",
                    "notifications_enabled",
                    True
                )
            )
        except Exception:
            return True

    # ==========================================
    # VALIDATE NOTIFICATION
    # ==========================================

    def normalize_notification(self, notification):

        if not isinstance(notification, dict):
            return None

        notification_id = str(
            notification.get("id", "")
        ).strip()

        if not notification_id:
            return None

        category = str(
            notification.get("category", "System")
        )

        if category not in self.CATEGORIES:
            category = "System"

        return {
            "id": notification_id,
            "title": str(
                notification.get("title", "Notification")
            ),
            "message": str(
                notification.get("message", "")
            ),
            "application": str(
                notification.get("application", "Novux")
            ),
            "category": category,
            "timestamp": str(
                notification.get("timestamp") or
                datetime.now().isoformat(timespec="seconds")
            ),
            "read": bool(notification.get("read", False))
        }

    # ==========================================
    # LOAD NOTIFICATIONS
    # ==========================================

    def load_notifications(self):

        if not self.storage_file.exists():
            self.notifications = []
            return

        try:
            with self.storage_file.open(
                "r",
                encoding="utf-8"
            ) as file:
                data = json.load(file)

            if not isinstance(data, list):
                self.notifications = []
                return

            valid_notifications = []

            for item in data:
                notification = self.normalize_notification(item)

                if notification is not None:
                    valid_notifications.append(notification)

            self.notifications = valid_notifications[
                :self.MAX_NOTIFICATIONS
            ]

        except (OSError, json.JSONDecodeError) as error:
            print(f"Notification loading error: {error}")
            self.notifications = []

    # ==========================================
    # SAVE NOTIFICATIONS
    # ==========================================

    def save_notifications(self):

        temporary_file = self.storage_file.with_suffix(".tmp")

        try:
            with temporary_file.open(
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    self.notifications,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            temporary_file.replace(self.storage_file)
            return True

        except OSError as error:
            print(f"Notification storage error: {error}")
            return False

    # ==========================================
    # ADD NOTIFICATION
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

        self.notifications.insert(0, notification)
        self.notifications = self.notifications[
            :self.MAX_NOTIFICATIONS
        ]

        self.save_notifications()

        self.notification_added.emit(dict(notification))
        self.notifications_changed.emit()

        return dict(notification)

    # ==========================================
    # RETRIEVE NOTIFICATIONS
    # ==========================================

    def get_notifications(self):

        return [
            dict(notification)
            for notification in self.notifications
        ]

    def get_latest_notifications(self, limit=20):

        try:
            limit = max(0, int(limit))
        except (TypeError, ValueError):
            limit = 20

        return [
            dict(notification)
            for notification in self.notifications[:limit]
        ]

    def get_notifications_by_category(self, category):

        if category == "All":
            return self.get_notifications()

        return [
            dict(notification)
            for notification in self.notifications
            if notification.get("category") == category
        ]

    def search_notifications(self, query):

        query = str(query).strip().casefold()

        if not query:
            return self.get_notifications()

        results = []

        for notification in self.notifications:

            searchable_text = " ".join([
                notification.get("title", ""),
                notification.get("message", ""),
                notification.get("application", ""),
                notification.get("category", "")
            ]).casefold()

            if query in searchable_text:
                results.append(dict(notification))

        return results

    # ==========================================
    # NOTIFICATION COUNTS
    # ==========================================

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
    # MARK AS READ
    # ==========================================

    def mark_as_read(self, notification_id):

        for notification in self.notifications:

            if notification.get("id") == notification_id:

                if notification.get("read", False):
                    return False

                notification["read"] = True

                self.save_notifications()
                self.notifications_changed.emit()

                return True

        return False

    def mark_as_unread(self, notification_id):

        for notification in self.notifications:

            if notification.get("id") == notification_id:

                if not notification.get("read", False):
                    return False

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

        return changed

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

        if len(self.notifications) == original_count:
            return False

        self.save_notifications()
        self.notifications_changed.emit()

        return True

    def clear_notifications(self):

        if not self.notifications:
            return False

        self.notifications.clear()

        self.save_notifications()
        self.notifications_changed.emit()

        return True

    def clear_notifications_by_category(self, category):

        original_count = len(self.notifications)

        self.notifications = [
            notification
            for notification in self.notifications
            if notification.get("category") != category
        ]

        if len(self.notifications) == original_count:
            return False

        self.save_notifications()
        self.notifications_changed.emit()

        return True
