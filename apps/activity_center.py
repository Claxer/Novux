from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QLineEdit,
    QComboBox,
    QListWidget,
    QListWidgetItem,
    QMessageBox
)


class ActivityCenter(QWidget):

    def __init__(self, activity_manager):
        super().__init__()

        self.activity_manager = activity_manager
        self.active_activity_id = None

        self.setObjectName("activityCenter")
        self.setWindowTitle("System Activity Center")
        self.setMinimumSize(600, 420)

        self.setup_ui()

        self.activity_manager.activities_changed.connect(
            self.refresh_activities
        )

        self.refresh_activities()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(22, 22, 22, 22)
        main_layout.setSpacing(12)

        title = QLabel("System Activity Center")
        title.setObjectName("activityTitle")

        subtitle = QLabel(
            "Review application activity and system events."
        )
        subtitle.setObjectName("activitySubtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Summary panel

        summary_frame = QFrame()
        summary_frame.setObjectName("activitySummary")

        summary_layout = QHBoxLayout(summary_frame)
        summary_layout.setContentsMargins(14, 12, 14, 12)

        total_column = QVBoxLayout()
        application_column = QVBoxLayout()
        system_column = QVBoxLayout()

        self.total_label = QLabel("0")
        self.total_label.setObjectName("activitySummaryValue")

        self.application_label = QLabel("0")
        self.application_label.setObjectName("activitySummaryValue")

        self.system_label = QLabel("0")
        self.system_label.setObjectName("activitySummaryValue")

        total_title = QLabel("TOTAL EVENTS")
        application_title = QLabel("APPLICATION EVENTS")
        system_title = QLabel("SYSTEM EVENTS")

        total_column.addWidget(total_title)
        total_column.addWidget(self.total_label)

        application_column.addWidget(application_title)
        application_column.addWidget(self.application_label)

        system_column.addWidget(system_title)
        system_column.addWidget(self.system_label)

        summary_layout.addLayout(total_column)
        summary_layout.addStretch()
        summary_layout.addLayout(application_column)
        summary_layout.addStretch()
        summary_layout.addLayout(system_column)

        main_layout.addWidget(summary_frame)

        # Search and category filters

        filter_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search activity history..."
        )
        self.search_input.setClearButtonEnabled(True)

        self.category_combo = QComboBox()
        self.category_combo.addItem("All")

        for category in self.activity_manager.CATEGORIES:
            self.category_combo.addItem(category)

        self.search_input.textChanged.connect(
            self.refresh_activities
        )

        self.category_combo.currentTextChanged.connect(
            self.refresh_activities
        )

        filter_layout.addWidget(self.search_input, 2)
        filter_layout.addWidget(self.category_combo, 1)

        main_layout.addLayout(filter_layout)

        # Activity list

        self.activity_list = QListWidget()
        self.activity_list.setObjectName("activityList")
        self.activity_list.itemDoubleClicked.connect(
            self.show_activity_details
        )
        self.activity_list.itemSelectionChanged.connect(
            self.update_selected_activity
        )

        main_layout.addWidget(self.activity_list, 1)

        # Action buttons

        button_layout = QHBoxLayout()

        self.refresh_button = QPushButton("Refresh")
        self.remove_button = QPushButton("Remove Selected")
        self.clear_button = QPushButton("Clear History")

        self.refresh_button.clicked.connect(
            self.refresh_activities
        )
        self.remove_button.clicked.connect(
            self.remove_selected_activity
        )
        self.clear_button.clicked.connect(
            self.clear_history
        )

        button_layout.addWidget(self.refresh_button)
        button_layout.addStretch()
        button_layout.addWidget(self.remove_button)
        button_layout.addWidget(self.clear_button)

        main_layout.addLayout(button_layout)

        self.status_label = QLabel("Activity history loaded.")
        self.status_label.setObjectName("activityStatus")

        main_layout.addWidget(self.status_label)

        self.remove_button.setEnabled(False)

    # ==========================================
    # REFRESH ACTIVITIES
    # ==========================================

    def refresh_activities(self, *_):

        category = self.category_combo.currentText()
        query = self.search_input.text().strip()

        activities = self.activity_manager.filter_activities(
            category,
            query
        )

        self.activity_list.clear()
        self.active_activity_id = None

        for activity in activities:

            timestamp = self.format_timestamp(
                activity.get("timestamp", "")
            )

            title = activity.get("title", "Activity")
            application = activity.get("application", "Novux")
            activity_category = activity.get("category", "System")

            item_text = (
                f"{title}\n"
                f"{application}  |  {activity_category}  |  {timestamp}"
            )

            item = QListWidgetItem(item_text)

            item.setData(
                Qt.ItemDataRole.UserRole,
                activity.get("id")
            )

            item.setToolTip(
                activity.get("description", "")
            )

            self.activity_list.addItem(item)

        if not activities:

            empty_item = QListWidgetItem(
                "No activity records found."
            )

            empty_item.setFlags(
                Qt.ItemFlag.NoItemFlags
            )

            self.activity_list.addItem(empty_item)

        self.update_summary()

        self.status_label.setText(
            f"Showing {len(activities)} activity records."
        )

        self.remove_button.setEnabled(False)

    # ==========================================
    # SUMMARY
    # ==========================================

    def update_summary(self):

        activities = self.activity_manager.get_activities()

        application_count = sum(
            1
            for activity in activities
            if activity.get("category") == "Applications"
        )

        system_count = sum(
            1
            for activity in activities
            if activity.get("category") != "Applications"
        )

        self.total_label.setText(str(len(activities)))
        self.application_label.setText(str(application_count))
        self.system_label.setText(str(system_count))

    # ==========================================
    # SELECTED ACTIVITY
    # ==========================================

    def update_selected_activity(self):

        selected_items = self.activity_list.selectedItems()

        self.active_activity_id = None

        if selected_items:
            self.active_activity_id = selected_items[0].data(
                Qt.ItemDataRole.UserRole
            )

        self.remove_button.setEnabled(
            bool(self.active_activity_id)
        )

    # ==========================================
    # FORMAT TIMESTAMP
    # ==========================================

    def format_timestamp(self, timestamp):

        try:
            value = datetime.fromisoformat(timestamp)

            return value.strftime(
                "%b %d, %Y  %I:%M:%S %p"
            )

        except (ValueError, TypeError):
            return str(timestamp or "Unknown date")

    # ==========================================
    # ACTIVITY DETAILS
    # ==========================================

    def show_activity_details(self, item):

        activity_id = item.data(
            Qt.ItemDataRole.UserRole
        )

        if not activity_id:
            return

        activity = self.activity_manager.get_activity(
            activity_id
        )

        if not activity:
            return

        details = (
            f"Title: {activity.get('title', 'Activity')}\n\n"
            f"Application: {activity.get('application', 'Novux')}\n\n"
            f"Category: {activity.get('category', 'System')}\n\n"
            f"Event Type: {activity.get('event_type', 'event')}\n\n"
            f"Date: {self.format_timestamp(activity.get('timestamp', ''))}\n\n"
            f"Description:\n{activity.get('description', 'No description available.')}"
        )

        QMessageBox.information(
            self,
            "Activity Details",
            details
        )

    # ==========================================
    # REMOVE SELECTED ACTIVITY
    # ==========================================

    def remove_selected_activity(self):

        if not self.active_activity_id:
            return

        result = QMessageBox.question(
            self,
            "Remove Activity",
            "Are you sure you want to remove this activity record?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if result != QMessageBox.StandardButton.Yes:
            return

        removed = self.activity_manager.remove_activity(
            self.active_activity_id
        )

        if removed:
            self.status_label.setText(
                "Activity record removed."
            )

        self.active_activity_id = None
        self.refresh_activities()

    # ==========================================
    # CLEAR HISTORY
    # ==========================================

    def clear_history(self):

        if not self.activity_manager.get_activities():
            QMessageBox.information(
                self,
                "Activity History",
                "There are no activity records to clear."
            )
            return

        result = QMessageBox.question(
            self,
            "Clear Activity History",
            "Are you sure you want to clear all activity history?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if result != QMessageBox.StandardButton.Yes:
            return

        self.activity_manager.clear_activities()

        self.status_label.setText(
            "Activity history cleared."
        )

        self.refresh_activities()
