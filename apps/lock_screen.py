from datetime import datetime

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
)


class LockScreen(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Novux Lock Screen")

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Dialog
        )

        self.setModal(True)

        self.setObjectName("novuxLockScreen")

        self.setup_ui()
        self.start_clock()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        self.setStyleSheet("""
            QDialog#novuxLockScreen {
                background-color: #080B14;
                color: #E8EEFF;
            }

            QLabel {
                color: #E8EEFF;
                background: transparent;
            }

            QLabel#brand {
                color: #48DDF5;
                font-size: 25px;
                font-weight: bold;
                letter-spacing: 4px;
            }

            QLabel#clock {
                color: #FFFFFF;
                font-size: 82px;
                font-weight: 300;
            }

            QLabel#date {
                color: #48DDF5;
                font-size: 19px;
            }

            QLabel#status {
                color: #8C9BB8;
                font-size: 13px;
                letter-spacing: 2px;
            }

            QLabel#lockIcon {
                color: #48DDF5;
                font-size: 38px;
            }

            QPushButton#unlockButton {
                background-color: #48DDF5;
                color: #080B14;
                border: none;
                border-radius: 10px;
                padding: 14px 35px;
                font-size: 15px;
                font-weight: bold;
            }

            QPushButton#unlockButton:hover {
                background-color: #75E8FA;
            }

            QFrame#lockCard {
                background-color: #131B2F;
                border: 1px solid #263750;
                border-radius: 20px;
            }
        """)

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            30, 35, 30, 35
        )

        main_layout.setSpacing(15)

        # Top branding
        brand = QLabel("✦  NOVUX")

        brand.setObjectName("brand")

        brand.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(brand)

        main_layout.addStretch()

        # Lock card
        card = QFrame()

        card.setObjectName("lockCard")
        card.setMaximumWidth(560)

        card_layout = QVBoxLayout(card)

        card_layout.setContentsMargins(
            55, 45, 55, 45
        )

        card_layout.setSpacing(18)

        # Lock icon
        lock_icon = QLabel("⌑")

        lock_icon.setObjectName("lockIcon")

        lock_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        card_layout.addWidget(lock_icon)

        # Clock
        self.clock_label = QLabel()

        self.clock_label.setObjectName("clock")

        self.clock_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        card_layout.addWidget(
            self.clock_label
        )

        # Date
        self.date_label = QLabel()

        self.date_label.setObjectName("date")

        self.date_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        card_layout.addWidget(
            self.date_label
        )

        # Separator
        separator = QFrame()

        separator.setFrameShape(
            QFrame.Shape.HLine
        )

        separator.setStyleSheet(
            "background-color: #263750;"
        )

        card_layout.addWidget(separator)

        # Status
        status = QLabel(
            "NOVUX SESSION LOCKED"
        )

        status.setObjectName("status")

        status.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        card_layout.addWidget(status)

        # Unlock button
        self.unlock_button = QPushButton(
            "UNLOCK NOVUX"
        )

        self.unlock_button.setObjectName(
            "unlockButton"
        )

        self.unlock_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.unlock_button.clicked.connect(
            self.unlock
        )

        card_layout.addSpacing(10)

        card_layout.addWidget(
            self.unlock_button
        )

        # Center card
        card_container = QHBoxLayout()

        card_container.addStretch()
        card_container.addWidget(card)
        card_container.addStretch()

        main_layout.addLayout(
            card_container
        )

        main_layout.addStretch()

        # Bottom information
        footer = QLabel(
            "NOVUX DESKTOP ENVIRONMENT  •  SECURE SESSION"
        )

        footer.setObjectName("status")

        footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(footer)

    # ==========================================
    # LIVE CLOCK
    # ==========================================

    def start_clock(self):

        self.clock_timer = QTimer(self)

        self.clock_timer.timeout.connect(
            self.update_clock
        )

        self.clock_timer.start(1000)

        self.update_clock()

    def update_clock(self):

        now = datetime.now()

        self.clock_label.setText(
            now.strftime("%I:%M")
        )

        self.date_label.setText(
            now.strftime("%A, %B %d, %Y")
        )

    # ==========================================
    # UNLOCK
    # ==========================================

    def unlock(self):

        self.accept()

    # ==========================================
    # PREVENT ESCAPE FROM CLOSING THE SCREEN
    # ==========================================

    def keyPressEvent(self, event):

        if event.key() == Qt.Key.Key_Escape:
            event.ignore()
            return

        super().keyPressEvent(event)
