from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QScrollArea,
    QSizePolicy,
)

from apps.application_registry import (
    get_applications,
    get_categories,
    search_applications,
)


class AppCenter(QWidget):

    app_selected = Signal(str)

    def __init__(self):
        super().__init__()

        self.setObjectName("appCenter")
        self.setMinimumSize(600, 420)

        self.applications = get_applications()

        self.setup_ui()
        self.refresh_applications()

    # ======================================
    # USER INTERFACE
    # ======================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 22, 24, 22)
        main_layout.setSpacing(16)

        # HEADER

        header_layout = QHBoxLayout()

        title_layout = QVBoxLayout()
        title_layout.setSpacing(4)

        self.title_label = QLabel("App Center")
        self.title_label.setObjectName("appCenterTitle")

        self.subtitle_label = QLabel(
            "Discover and launch applications available in Novux."
        )
        self.subtitle_label.setObjectName("appCenterSubtitle")

        title_layout.addWidget(self.title_label)
        title_layout.addWidget(self.subtitle_label)

        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        self.count_label = QLabel("0 Applications")
        self.count_label.setObjectName("appCenterCount")

        header_layout.addWidget(
            self.count_label,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        main_layout.addLayout(header_layout)

        # SEARCH AND FILTERS

        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(10)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("appCenterSearch")
        self.search_input.setPlaceholderText(
            "Search applications..."
        )
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(
            self.refresh_applications
        )

        self.category_filter = QComboBox()
        self.category_filter.setObjectName(
            "appCenterCategoryFilter"
        )
        self.category_filter.addItem("All")

        self.category_filter.addItems(
            get_categories()
        )

        self.category_filter.currentTextChanged.connect(
            self.refresh_applications
        )

        filter_layout.addWidget(
            self.search_input,
            stretch=1
        )

        filter_layout.addWidget(
            self.category_filter
        )

        main_layout.addLayout(filter_layout)

        # APPLICATION SCROLL AREA

        self.scroll_area = QScrollArea()
        self.scroll_area.setObjectName(
            "appCenterScrollArea"
        )
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.app_container = QWidget()
        self.app_container.setObjectName(
            "appCenterContainer"
        )

        self.app_grid = QGridLayout(
            self.app_container
        )
        self.app_grid.setContentsMargins(4, 4, 4, 4)
        self.app_grid.setHorizontalSpacing(14)
        self.app_grid.setVerticalSpacing(14)
        self.app_grid.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.scroll_area.setWidget(
            self.app_container
        )

        main_layout.addWidget(
            self.scroll_area,
            stretch=1
        )

        # EMPTY STATE

        self.empty_label = QLabel(
            "No applications found."
        )
        self.empty_label.setObjectName(
            "appCenterEmpty"
        )
        self.empty_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        self.empty_label.hide()

        main_layout.addWidget(self.empty_label)

    # ======================================
    # APPLICATION CARDS
    # ======================================

    def create_application_card(self, application):

        card = QFrame()
        card.setObjectName("appCenterCard")
        card.setMinimumHeight(190)
        card.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 14, 16, 14)
        card_layout.setSpacing(8)

        # ICON AND CATEGORY

        top_layout = QHBoxLayout()

        icon_label = QLabel(
            application["icon"]
        )
        icon_label.setObjectName(
            "appCenterAppIcon"
        )
        icon_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        icon_label.setFixedSize(44, 44)

        top_layout.addWidget(icon_label)
        top_layout.addStretch()

        category_label = QLabel(
            application["category"]
        )
        category_label.setObjectName(
            "appCenterAppCategory"
        )

        top_layout.addWidget(
            category_label,
            alignment=Qt.AlignmentFlag.AlignTop
        )

        card_layout.addLayout(top_layout)

        # APPLICATION NAME

        name_label = QLabel(
            application["name"]
        )
        name_label.setObjectName(
            "appCenterAppName"
        )
        name_label.setWordWrap(True)

        card_layout.addWidget(name_label)

        # DESCRIPTION

        description_label = QLabel(
            application["description"]
        )
        description_label.setObjectName(
            "appCenterAppDescription"
        )
        description_label.setWordWrap(True)
        description_label.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        card_layout.addWidget(
            description_label,
            stretch=1
        )

        # LAUNCH BUTTON

        launch_button = QPushButton("Open Application")
        launch_button.setObjectName(
            "appCenterLaunchButton"
        )
        launch_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        app_id = application["id"]

        launch_button.clicked.connect(
            lambda checked=False, value=app_id:
            self.app_selected.emit(value)
        )

        card_layout.addWidget(launch_button)

        return card

    # ======================================
    # REFRESH APPLICATIONS
    # ======================================

    def refresh_applications(self):

        # Remove existing cards.

        while self.app_grid.count():

            item = self.app_grid.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        # Search and filter.

        query = self.search_input.text()

        category = self.category_filter.currentText()

        results = search_applications(
            query=query,
            category=category
        )

        self.count_label.setText(
            f"{len(results)} Applications"
        )

        # Display empty state.

        self.empty_label.setVisible(
            len(results) == 0
        )

        self.scroll_area.setVisible(
            len(results) > 0
        )

        # Create application cards.

        columns = 3

        for index, application in enumerate(results):

            row = index // columns
            column = index % columns

            card = self.create_application_card(
                application
            )

            self.app_grid.addWidget(
                card,
                row,
                column
            )

    # ======================================
    # APPLICATION ACCESS
    # ======================================

    def get_application_count(self):

        return len(self.applications)
