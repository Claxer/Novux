from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
)


class PowerMenu(QDialog):

    action_requested = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Novux Power Menu")
        self.setObjectName("novuxPowerMenu")
        self.setFixedSize(420, 460)
        self.setWindowModality(
            Qt.WindowModality.ApplicationModal
        )

        self.setup_ui()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        self.setStyleSheet("""
            QDialog#novuxPowerMenu {
                background-color: #080B14;
                color: #E8EEFF;
                border: 1px solid #26334D;
            }

            QLabel#powerTitle {
                color: #E8EEFF;
                font-size: 24px;
                font-weight: bold;
            }

            QLabel#powerSubtitle {
                color: #8998B5;
                font-size: 12px;
            }

            QLabel#powerSection {
                color: #48DDF5;
                font-size: 10px;
                font-weight: bold;
            }

            QPushButton#powerAction {
                background-color: #131B2F;
                color: #E8EEFF;
                border: 1px solid #26334D;
                border-radius: 9px;
                padding: 13px;
                text-align: left;
                font-size: 13px;
            }

            QPushButton#powerAction:hover {
                background-color: #1B2942;
                border: 1px solid #48DDF5;
            }

            QPushButton#powerCancel {
                background-color: #202A3D;
                color: #E8EEFF;
                border: none;
                border-radius: 7px;
                padding: 10px 20px;
            }

            QPushButton#powerCancel:hover {
                background-color: #30415D;
            }

            QFrame#powerSeparator {
                background-color: #26334D;
                max-height: 1px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 20)
        layout.setSpacing(14)

        # Header
        title = QLabel("Power Options")
        title.setObjectName("powerTitle")

        subtitle = QLabel(
            "Manage your Novux desktop session."
        )
        subtitle.setObjectName("powerSubtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        # Separator
        separator = QFrame()
        separator.setObjectName("powerSeparator")
        separator.setFrameShape(QFrame.Shape.HLine)

        layout.addWidget(separator)

        section = QLabel("SESSION")
        section.setObjectName("powerSection")

        layout.addWidget(section)

        self.add_action(
            layout,
            "🔒  Lock Screen",
            "lock"
        )

        self.add_action(
            layout,
            "◐  Sleep Mode",
            "sleep"
        )

        # Separator
        separator = QFrame()
        separator.setObjectName("powerSeparator")
        separator.setFrameShape(QFrame.Shape.HLine)

        layout.addWidget(separator)

        section = QLabel("POWER")
        section.setObjectName("powerSection")

        layout.addWidget(section)

        self.add_action(
            layout,
            "↻  Restart Novux",
            "restart"
        )

        self.add_action(
            layout,
            "⏻  Shut Down Novux",
            "shutdown"
        )

        layout.addStretch()

        # Cancel
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        cancel_button = QPushButton("Cancel")
        cancel_button.setObjectName("powerCancel")
        cancel_button.clicked.connect(self.reject)

        button_layout.addWidget(cancel_button)

        layout.addLayout(button_layout)

    # ==========================================
    # POWER ACTION BUTTONS
    # ==========================================

    def add_action(self, layout, text, action):

        button = QPushButton(text)
        button.setObjectName("powerAction")
        button.setMinimumHeight(45)

        button.clicked.connect(
            lambda checked=False, selected=action:
            self.request_action(selected)
        )

        layout.addWidget(button)

    # ==========================================
    # ACTION SIGNAL
    # ==========================================

    def request_action(self, action):

        self.action_requested.emit(action)
        self.accept()
