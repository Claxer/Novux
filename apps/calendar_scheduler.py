import json
from pathlib import Path
from datetime import datetime

from PySide6.QtCore import Qt, QDate
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QTextEdit, QDateEdit,
    QTimeEdit, QTableWidget, QTableWidgetItem,
    QMessageBox, QHeaderView, QFrame
)


class CalendarScheduler(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("calendarScheduler")

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )

        self.data_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.events_file = (
            self.data_directory / "calendar_events.json"
        )

        self.events = []
        self.load_events()
        self.setup_ui()
        self.populate_events()

    def load_events(self):

        if not self.events_file.exists():
            return

        try:
            with self.events_file.open(
                "r", encoding="utf-8"
            ) as file:
                data = json.load(file)

            if isinstance(data, list):
                self.events = data

        except (OSError, json.JSONDecodeError):
            self.events = []

    def save_events(self):

        temporary_file = self.events_file.with_suffix(".tmp")

        try:
            with temporary_file.open(
                "w", encoding="utf-8"
            ) as file:
                json.dump(
                    self.events,
                    file,
                    indent=4
                )

            temporary_file.replace(self.events_file)

        except OSError as error:
            QMessageBox.warning(
                self,
                "Save Error",
                f"Could not save calendar events:\n{error}"
            )

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(12)

        title = QLabel("Calendar & Scheduler")
        title.setObjectName("appTitle")

        subtitle = QLabel(
            "Organize events, appointments and reminders."
        )
        subtitle.setObjectName("appDescription")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        form = QFrame()
        form.setObjectName("calendarForm")

        form_layout = QVBoxLayout(form)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Event title")

        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText(
            "Event description..."
        )
        self.description_input.setMaximumHeight(75)

        date_row = QHBoxLayout()

        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setDisplayFormat("yyyy-MM-dd")

        self.time_input = QTimeEdit()
        self.time_input.setDisplayFormat("hh:mm AP")

        date_row.addWidget(QLabel("Date"))
        date_row.addWidget(self.date_input)
        date_row.addWidget(QLabel("Time"))
        date_row.addWidget(self.time_input)

        form_layout.addWidget(self.title_input)
        form_layout.addWidget(self.description_input)
        form_layout.addLayout(date_row)

        buttons = QHBoxLayout()

        add_button = QPushButton("Add Event")
        add_button.clicked.connect(self.add_event)

        delete_button = QPushButton("Delete Selected")
        delete_button.clicked.connect(self.delete_event)

        buttons.addWidget(add_button)
        buttons.addWidget(delete_button)

        form_layout.addLayout(buttons)

        layout.addWidget(form)

        section = QLabel("SCHEDULED EVENTS")
        section.setObjectName("sectionTitle")
        layout.addWidget(section)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels([
            "Event",
            "Date",
            "Time",
            "Description"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        layout.addWidget(self.table, 1)

        self.status_label = QLabel("CALENDAR READY")
        self.status_label.setObjectName("appStatus")
        layout.addWidget(self.status_label)

    def add_event(self):

        title = self.title_input.text().strip()

        if not title:
            QMessageBox.warning(
                self,
                "Missing Title",
                "Please enter an event title."
            )
            return

        event = {
            "title": title,
            "description": self.description_input.toPlainText().strip(),
            "date": self.date_input.date().toString("yyyy-MM-dd"),
            "time": self.time_input.time().toString("HH:mm"),
            "created": datetime.now().isoformat()
        }

        self.events.append(event)

        self.events.sort(
            key=lambda item: (
                item.get("date", ""),
                item.get("time", "")
            )
        )

        self.save_events()
        self.populate_events()

        self.title_input.clear()
        self.description_input.clear()

        self.status_label.setText(
            f"EVENT ADDED  /  {title}"
        )

    def populate_events(self):

        self.table.setRowCount(0)

        for event in self.events:

            row = self.table.rowCount()
            self.table.insertRow(row)

            values = [
                event.get("title", ""),
                event.get("date", ""),
                event.get("time", ""),
                event.get("description", "")
            ]

            for column, value in enumerate(values):
                self.table.setItem(
                    row,
                    column,
                    QTableWidgetItem(str(value))
                )

        self.status_label.setText(
            f"{len(self.events)} SCHEDULED EVENTS"
        )

    def delete_event(self):

        row = self.table.currentRow()

        if row < 0:
            QMessageBox.information(
                self,
                "Select Event",
                "Select an event first."
            )
            return

        confirmation = QMessageBox.question(
            self,
            "Delete Event",
            "Delete the selected event?",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        if row < len(self.events):
            self.events.pop(row)

        self.save_events()
        self.populate_events()
