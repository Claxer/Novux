from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QScrollArea,
    QLineEdit,
    QComboBox,
    QMessageBox,
)


class NotificationCenter(QWidget):

    def __init__(self, notification_manager):
        super().__init__()

        self.notification_manager = notification_manager
        self.active_category = "All"

        self.setObjectName("notificationCenter")
        self.setWindowTitle("Notification Center")
        self.setMinimumSize(650, 500)

        self.setup_ui()
        self.connect_signals()
        self.refresh_notifications()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 22, 24, 22)
        main_layout.setSpacing(14)

        header_layout = QHBoxLayout()
        title_layout = QVBoxLayout()

        self.title_label = QLabel("Notification Center")
        self.title_label.setObjectName("notificationTitle")

        self.subtitle_label = QLabel(
            "Stay updated with activity across Novux."
        )
        self.subtitle_label.setObjectName("notificationSubtitle")

        title_layout.addWidget(self.title_label)
        title_layout.addWidget(self.subtitle_label)

        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        self.mark_read_button = QPushButton("Mark All Read")
        self.mark_read_button.setObjectName(
            "notificationMarkReadButton"
        )

        self.clear_button = QPushButton("Clear All")
        self.clear_button.setObjectName(
            "notificationClearButton"
        )

        header_layout.addWidget(self.mark_read_button)
        header_layout.addWidget(self.clear_button)

        main_layout.addLayout(header_layout)

        # Summary
        summary_layout = QHBoxLayout()

        self.total_label = QLabel("0 Notifications")
        self.total_label.setObjectName("notificationTotal")

        self.unread_label = QLabel("0 Unread")
        self.unread_label.setObjectName("notificationUnread")

        self.read_label = QLabel("0 Read")
        self.read_label.setObjectName("notificationTotal")

        summary_layout.addWidget(self.total_label)
        summary_layout.addWidget(self.unread_label)
        summary_layout.addWidget(self.read_label)
        summary_layout.addStretch()

        main_layout.addLayout(summary_layout)

        # Search
        self.search_input = QLineEdit()
        self.search_input.setObjectName("notificationSearch")
        self.search_input.setPlaceholderText(
            "Search notifications..."
        )
        self.search_input.setClearButtonEnabled(True)

        main_layout.addWidget(self.search_input)

        # Filters
        filter_layout = QHBoxLayout()

        self.category_filter = QComboBox()
        self.category_filter.setObjectName(
            "notificationCategoryFilter"
        )
        self.category_filter.addItems([
            "All",
            "Unread",
            "System",
            "Applications",
            "Security",
            "Updates",
        ])

        self.sort_filter = QComboBox()
        self.sort_filter.setObjectName(
            "notificationSortFilter"
        )
        self.sort_filter.addItems([
            "Newest First",
            "Oldest First",
        ])

        filter_layout.addWidget(QLabel("Category:"))
        filter_layout.addWidget(self.category_filter)
        filter_layout.addSpacing(12)
        filter_layout.addWidget(QLabel("Sort:"))
        filter_layout.addWidget(self.sort_filter)
        filter_layout.addStretch()

        main_layout.addLayout(filter_layout)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setObjectName("notificationSeparator")

        main_layout.addWidget(separator)

        # Notification list
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setObjectName(
            "notificationScrollArea"
        )
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.notification_container = QWidget()
        self.notification_container.setObjectName(
            "notificationContainer"
        )

        self.notification_layout = QVBoxLayout(
            self.notification_container
        )
        self.notification_layout.setContentsMargins(4, 4, 8, 4)
        self.notification_layout.setSpacing(12)
        self.notification_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.scroll_area.setWidget(self.notification_container)
        main_layout.addWidget(self.scroll_area)

        # Signals
        self.search_input.textChanged.connect(
            self.refresh_notifications
        )
        self.category_filter.currentTextChanged.connect(
            self.change_category
        )
        self.sort_filter.currentTextChanged.connect(
            self.refresh_notifications
        )
        self.mark_read_button.clicked.connect(
            self.mark_all_as_read
        )
        self.clear_button.clicked.connect(
            self.clear_all_notifications
        )

    # ==========================================
    # SIGNAL CONNECTIONS
    # ==========================================

    def connect_signals(self):

        self.notification_manager.notifications_changed.connect(
            self.refresh_notifications
        )

    # ==========================================
    # CATEGORY FILTER
    # ==========================================

    def change_category(self, category):

        self.active_category = category
        self.refresh_notifications()

    # ==========================================
    # REFRESH NOTIFICATIONS
    # ==========================================

    def refresh_notifications(self):

        while self.notification_layout.count():

            item = self.notification_layout.takeAt(0)
            widget = item.widget()

            if widget:
                widget.deleteLater()

        all_notifications = (
            self.notification_manager.get_notifications()
        )

        if not isinstance(all_notifications, list):
            all_notifications = []

        unread_count = sum(
            1 for item in all_notifications
            if not item.get("read", False)
        )

        total_count = len(all_notifications)
        read_count = total_count - unread_count

        self.total_label.setText(
            f"{total_count} Notifications"
        )
        self.unread_label.setText(
            f"{unread_count} Unread"
        )
        self.read_label.setText(
            f"{read_count} Read"
        )

        self.mark_read_button.setEnabled(
            unread_count > 0
        )
        self.clear_button.setEnabled(
            total_count > 0
        )

        # Category filtering
        if self.active_category == "Unread":

            notifications = [
                item for item in all_notifications
                if not item.get("read", False)
            ]

        elif self.active_category == "All":

            notifications = list(all_notifications)

        else:

            notifications = [
                item for item in all_notifications
                if item.get("category", "System")
                == self.active_category
            ]

        # Search filtering
        query = self.search_input.text().strip().lower()

        if query:

            notifications = [
                item for item in notifications
                if query in " ".join([
                    str(item.get("title", "")),
                    str(item.get("message", "")),
                    str(item.get("application", "")),
                    str(item.get("category", "")),
                ]).lower()
            ]

        # Sorting
        reverse_order = (
            self.sort_filter.currentText() == "Newest First"
        )

        notifications.sort(
            key=lambda item: str(item.get("timestamp", "")),
            reverse=reverse_order
        )

        if not notifications:

            empty_label = QLabel(
                "No notifications found.\n"
                "Try changing your filter or search."
            )
            empty_label.setObjectName(
                "notificationEmptyLabel"
            )
            empty_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            self.notification_layout.addWidget(empty_label)
            return

        for notification in notifications:

            card = self.create_notification_card(notification)
            self.notification_layout.addWidget(card)

    # ==========================================
    # CREATE NOTIFICATION CARD
    # ==========================================

    def create_notification_card(self, notification):

        card = QFrame()
        card.setObjectName("notificationCard")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 14, 16, 14)
        card_layout.setSpacing(8)

        top_layout = QHBoxLayout()

        title = QLabel(
            str(notification.get("title", "Notification"))
        )
        title.setObjectName("notificationCardTitle")

        top_layout.addWidget(title)
        top_layout.addStretch()

        is_read = notification.get("read", False)

        if not is_read:

            unread_indicator = QLabel("NEW")
            unread_indicator.setObjectName(
                "notificationNewIndicator"
            )
            top_layout.addWidget(unread_indicator)

        card_layout.addLayout(top_layout)

        message = QLabel(
            str(notification.get("message", ""))
        )
        message.setObjectName("notificationCardMessage")
        message.setWordWrap(True)

        card_layout.addWidget(message)

        info_layout = QHBoxLayout()

        application = QLabel(
            str(notification.get("application", "Novux"))
        )
        application.setObjectName(
            "notificationCardApplication"
        )

        category = QLabel(
            str(notification.get("category", "System"))
        )
        category.setObjectName(
            "notificationCardCategory"
        )

        timestamp = QLabel(
            self.format_timestamp(
                notification.get("timestamp", "")
            )
        )
        timestamp.setObjectName(
            "notificationCardTimestamp"
        )

        info_layout.addWidget(application)
        info_layout.addWidget(category)
        info_layout.addStretch()
        info_layout.addWidget(timestamp)

        card_layout.addLayout(info_layout)

        # Actions
        action_layout = QHBoxLayout()
        action_layout.addStretch()

        notification_id = notification.get("id")

        if notification_id is not None:

            if is_read:

                read_button = QPushButton("Mark Unread")
                read_button.setObjectName(
                    "notificationReadButton"
                )
                read_button.clicked.connect(
                    lambda checked=False, nid=notification_id:
                    self.notification_manager.mark_as_unread(nid)
                )

            else:

                read_button = QPushButton("Mark as Read")
                read_button.setObjectName(
                    "notificationReadButton"
                )
                read_button.clicked.connect(
                    lambda checked=False, nid=notification_id:
                    self.notification_manager.mark_as_read(nid)
                )

            action_layout.addWidget(read_button)

            dismiss_button = QPushButton("Dismiss")
            dismiss_button.setObjectName(
                "notificationDismissButton"
            )
            dismiss_button.clicked.connect(
                lambda checked=False, nid=notification_id:
                self.notification_manager.remove_notification(nid)
            )

            action_layout.addWidget(dismiss_button)

        card_layout.addLayout(action_layout)

        card.setProperty("unread", not is_read)

        return card

    # ==========================================
    # TIMESTAMP FORMAT
    # ==========================================

    def format_timestamp(self, timestamp):

        try:

            parsed_date = datetime.fromisoformat(
                str(timestamp)
            )

            return parsed_date.strftime(
                "%b %d, %Y  |  %I:%M %p"
            )

        except (ValueError, TypeError):

            return "Unknown time"

    # ==========================================
    # MARK ALL AS READ
    # ==========================================

    def mark_all_as_read(self):

        self.notification_manager.mark_all_as_read()

    # ==========================================
    # CLEAR ALL NOTIFICATIONS
    # ==========================================

    def clear_all_notifications(self):

        if not self.notification_manager.get_notifications():
            return

        confirmation = QMessageBox.question(
            self,
            "Clear Notifications",
            "Are you sure you want to clear all notifications?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        self.notification_manager.clear_notifications()
