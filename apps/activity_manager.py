import json
import uuid

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QObject, Signal


class ActivityManager(QObject):

    activity_added = Signal(object)
    activities_changed = Signal()

    MAX_ACTIVITIES = 300

    CATEGORIES = [
        "Applications",
        "System",
        "Security",
        "Storage",
        "Network",
        "Updates"
    ]

    def __init__(self):
        super().__init__()

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )
        self.data_directory.mkdir(parents=True, exist_ok=True)

        self.storage_file = (
            self.data_directory / "activity_history.json"
        )

        self.activities = []
        self.load_activities()

    # ==========================================
    # DATA VALIDATION
    # ==========================================

    def normalize_activity(self, activity):

        if not isinstance(activity, dict):
            return None

        activity_id = str(activity.get("id", "")).strip()

        if not activity_id:
            return None

        category = str(
            activity.get("category", "System")
        )

        if category not in self.CATEGORIES:
            category = "System"

        timestamp = str(
            activity.get("timestamp") or
            datetime.now().isoformat(timespec="seconds")
        )

        return {
            "id": activity_id,
            "title": str(activity.get("title", "Activity")),
            "description": str(activity.get("description", "")),
            "application": str(activity.get("application", "Novux")),
            "category": category,
            "event_type": str(activity.get("event_type", "event")),
            "timestamp": timestamp
        }

    # ==========================================
    # LOAD ACTIVITY HISTORY
    # ==========================================

    def load_activities(self):

        if not self.storage_file.exists():
            self.activities = []
            return

        try:
            with self.storage_file.open(
                "r",
                encoding="utf-8"
            ) as file:
                data = json.load(file)

            if not isinstance(data, list):
                self.activities = []
                return

            valid_activities = []

            for item in data:
                activity = self.normalize_activity(item)

                if activity is not None:
                    valid_activities.append(activity)

            self.activities = valid_activities[
                :self.MAX_ACTIVITIES
            ]

        except (OSError, json.JSONDecodeError) as error:
            print(f"Activity history loading error: {error}")
            self.activities = []

    # ==========================================
    # SAVE ACTIVITY HISTORY
    # ==========================================

    def save_activities(self):

        temporary_file = self.storage_file.with_suffix(".tmp")

        try:
            with temporary_file.open(
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    self.activities,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            temporary_file.replace(self.storage_file)
            return True

        except OSError as error:
            print(f"Activity history storage error: {error}")
            return False

    # ==========================================
    # RECORD ACTIVITY
    # ==========================================

    def record_activity(
        self,
        title,
        description="",
        application="Novux",
        category="System",
        event_type="event"
    ):

        category = str(category)

        if category not in self.CATEGORIES:
            category = "System"

        activity = {
            "id": str(uuid.uuid4()),
            "title": str(title),
            "description": str(description),
            "application": str(application),
            "category": category,
            "event_type": str(event_type),
            "timestamp": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.activities.insert(0, activity)
        self.activities = self.activities[:self.MAX_ACTIVITIES]

        self.save_activities()

        self.activity_added.emit(dict(activity))
        self.activities_changed.emit()

        return dict(activity)

    # ==========================================
    # APPLICATION ACTIVITY
    # ==========================================

    def record_application_opened(self, application):

        application = str(application)

        return self.record_activity(
            title=f"{application} opened",
            description=(
                f"The {application} application was opened."
            ),
            application=application,
            category="Applications",
            event_type="application_opened"
        )

    def record_application_closed(self, application):

        application = str(application)

        return self.record_activity(
            title=f"{application} closed",
            description=(
                f"The {application} application was closed."
            ),
            application=application,
            category="Applications",
            event_type="application_closed"
        )

    # ==========================================
    # NOTIFICATION ACTIVITY
    # ==========================================

    def record_notification(self, notification):

        if not isinstance(notification, dict):
            return None

        category = notification.get("category", "System")

        if category not in self.CATEGORIES:
            category = "System"

        return self.record_activity(
            title=(
                "Notification: "
                + str(notification.get("title", "Notification"))
            ),
            description=str(notification.get("message", "")),
            application=str(
                notification.get("application", "Novux")
            ),
            category=category,
            event_type="notification"
        )

    # ==========================================
    # RETRIEVE ACTIVITIES
    # ==========================================

    def get_activities(self):

        return [
            dict(activity)
            for activity in self.activities
        ]

    def get_latest_activities(self, limit=20):

        try:
            limit = max(0, int(limit))
        except (TypeError, ValueError):
            limit = 20

        return [
            dict(activity)
            for activity in self.activities[:limit]
        ]

    def get_activities_by_category(self, category):

        if category == "All":
            return self.get_activities()

        return [
            dict(activity)
            for activity in self.activities
            if activity.get("category") == category
        ]

    def get_activity(self, activity_id):

        for activity in self.activities:
            if activity.get("id") == activity_id:
                return dict(activity)

        return None

    # ==========================================
    # SEARCH ACTIVITIES
    # ==========================================

    def search_activities(self, query):

        query = str(query).strip().casefold()

        if not query:
            return self.get_activities()

        results = []

        for activity in self.activities:

            searchable_text = " ".join([
                str(activity.get("title", "")),
                str(activity.get("description", "")),
                str(activity.get("application", "")),
                str(activity.get("category", "")),
                str(activity.get("event_type", ""))
            ]).casefold()

            if query in searchable_text:
                results.append(dict(activity))

        return results

    # ==========================================
    # FILTER ACTIVITIES
    # ==========================================

    def filter_activities(self, category="All", query=""):

        results = self.get_activities()

        if category != "All":
            results = [
                activity
                for activity in results
                if activity.get("category") == category
            ]

        query = str(query).strip().casefold()

        if query:
            results = [
                activity
                for activity in results
                if query in " ".join([
                    str(activity.get("title", "")),
                    str(activity.get("description", "")),
                    str(activity.get("application", "")),
                    str(activity.get("category", "")),
                    str(activity.get("event_type", ""))
                ]).casefold()
            ]

        return results

    # ==========================================
    # CATEGORY COUNTS
    # ==========================================

    def get_category_counts(self):

        counts = {
            "All": len(self.activities)
        }

        for category in self.CATEGORIES:
            counts[category] = sum(
                1
                for activity in self.activities
                if activity.get("category") == category
            )

        return counts

    # ==========================================
    # REMOVE ACTIVITY
    # ==========================================

    def remove_activity(self, activity_id):

        original_count = len(self.activities)

        self.activities = [
            activity
            for activity in self.activities
            if activity.get("id") != activity_id
        ]

        if len(self.activities) == original_count:
            return False

        self.save_activities()
        self.activities_changed.emit()

        return True

    # ==========================================
    # CLEAR ACTIVITY HISTORY
    # ==========================================

    def clear_activities(self):

        if not self.activities:
            return False

        self.activities.clear()

        self.save_activities()
        self.activities_changed.emit()

        return True
