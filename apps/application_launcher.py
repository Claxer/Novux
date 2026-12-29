from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QFrame,
    QScrollArea,
    QSizePolicy,
)

from apps.application_registry import (
    get_applications,
    search_applications as registry_search_applications,
)


class ApplicationLauncher(QWidget):

    app_selected = Signal(str)

    def __init__(self):
        super().__init__()

        self.setObjectName("applicationLauncher")

        # Load applications from the central registry.
        self.applications = get_applications()

        self.setup_ui()
        self.populate_applications()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            25, 25, 25, 25
        )

        main_layout.setSpacing(18)

        # HEADER

        header_layout = QHBoxLayout()

        header_text = QVBoxLayout()

        title = QLabel("Application Launcher")
        title.setObjectName("launcherTitle")

        subtitle = QLabel(
            "Discover and launch your Novux applications."
        )

        subtitle.setObjectName("launcherSubtitle")

        header_text.addWidget(title)
        header_text.addWidget(subtitle)

        header_layout.addLayout(header_text)
        header_layout.addStretch()

        main_layout.addLayout(header_layout)

        # SEARCH FIELD

        self.search_input = QLineEdit()

        self.search_input.setObjectName(
            "launcherSearch"
        )

        self.search_input.setPlaceholderText(
            "Search applications..."
        )

        self.search_input.setClearButtonEnabled(True)

        self.search_input.textChanged.connect(
            self.search_applications
        )

        main_layout.addWidget(self.search_input)

        # APPLICATION COUNT

        self.application_count = QLabel()

        self.application_count.setObjectName(
            "launcherCount"
        )

        main_layout.addWidget(
            self.application_count
        )

        # SCROLL AREA

        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(True)

        self.scroll_area.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.scroll_area.setObjectName(
            "launcherScrollArea"
        )

        self.application_container = QWidget()

        self.application_container.setObjectName(
            "launcherContainer"
        )

        self.grid_layout = QGridLayout(
            self.application_container
        )

        self.grid_layout.setContentsMargins(
            5, 5, 5, 5
        )

        self.grid_layout.setSpacing(14)

        self.scroll_area.setWidget(
            self.application_container
        )

        main_layout.addWidget(
            self.scroll_area,
            1
        )

        # FOOTER

        footer = QLabel(
            "NOVUX  /  APPLICATION CENTER"
        )

        footer.setObjectName("launcherFooter")

        main_layout.addWidget(footer)

    # ==========================================
    # APPLICATION CARDS
    # ==========================================

    def create_application_card(self, application):

        card = QPushButton()

        card.setObjectName("launcherAppCard")

        card.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        card.setMinimumHeight(125)

        card.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        card.setToolTip(
            application["description"]
        )

        card_layout = QVBoxLayout(card)

        card_layout.setContentsMargins(
            15, 14, 15, 14
        )

        card_layout.setSpacing(7)

        # APPLICATION ICON

        icon = QLabel(
            application["icon"]
        )

        icon.setObjectName(
            "launcherAppIcon"
        )

        # APPLICATION NAME

        name = QLabel(
            application["name"]
        )

        name.setObjectName(
            "launcherAppName"
        )

        # DESCRIPTION

        description = QLabel(
            application["description"]
        )

        description.setObjectName(
            "launcherAppDescription"
        )

        description.setWordWrap(True)

        # CATEGORY

        category = QLabel(
            application["category"].upper()
        )

        category.setObjectName(
            "launcherAppCategory"
        )

        card_layout.addWidget(icon)
        card_layout.addWidget(name)
        card_layout.addWidget(description)
        card_layout.addStretch()
        card_layout.addWidget(category)

        # APPLICATION LAUNCH

        app_id = application["id"]

        card.clicked.connect(
            lambda checked=False, key=app_id:
            self.launch_application(key)
        )

        return card

    # ==========================================
    # POPULATE APPLICATION GRID
    # ==========================================

    def populate_applications(self, search_text=""):

        # Remove previous application cards.

        while self.grid_layout.count():

            item = self.grid_layout.takeAt(0)

            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        # Search using the central registry.

        filtered_applications = registry_search_applications(
            query=search_text
        )

        # Display application cards.

        columns = 3

        for index, application in enumerate(
            filtered_applications
        ):

            row = index // columns
            column = index % columns

            card = self.create_application_card(
                application
            )

            self.grid_layout.addWidget(
                card,
                row,
                column
            )

        # APPLICATION COUNT

        self.application_count.setText(
            f"{len(filtered_applications)} APPLICATIONS AVAILABLE"
        )

        # EMPTY SEARCH RESULT

        if not filtered_applications:

            empty_label = QLabel(
                "No applications found."
            )

            empty_label.setObjectName(
                "launcherEmptyMessage"
            )

            empty_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            self.grid_layout.addWidget(
                empty_label,
                0,
                0,
                1,
                columns
            )

    # ==========================================
    # SEARCH
    # ==========================================

    def search_applications(self, text):

        self.populate_applications(text)

    # ==========================================
    # LAUNCH APPLICATION
    # ==========================================

    def launch_application(self, app_id):

        self.app_selected.emit(app_id)

