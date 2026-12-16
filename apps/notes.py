import json
import uuid

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QTextEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QMessageBox,
    QSplitter,
    QComboBox,
)


class NovuxNotes(QWidget):

    CATEGORIES = [
        "General",
        "School",
        "Work",
        "Personal",
        "Ideas",
    ]

    def __init__(self):
        super().__init__()

        self.setObjectName("novuxNotes")
        self.setWindowTitle("Novux Notes")
        self.setMinimumSize(700, 500)

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )
        self.data_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.notes_file = self.data_directory / "notes.json"

        self.notes = []
        self.current_note_id = None

        self.load_notes()
        self.setup_ui()
        self.populate_notes()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(12)

        title = QLabel("Novux Notes")
        title.setObjectName("notesTitle")

        subtitle = QLabel(
            "Create, organize, and manage your personal notes."
        )
        subtitle.setObjectName("notesSubtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Left panel
        left_widget = QWidget()
        left_panel = QVBoxLayout(left_widget)
        left_panel.setContentsMargins(0, 0, 0, 0)
        left_panel.setSpacing(10)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search your notes..."
        )
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(
            self.populate_notes
        )

        self.category_filter = QComboBox()
        self.category_filter.addItems([
            "All Categories",
            *self.CATEGORIES,
        ])
        self.category_filter.currentTextChanged.connect(
            self.populate_notes
        )

        self.sort_filter = QComboBox()
        self.sort_filter.addItems([
            "Newest First",
            "Oldest First",
            "Title A-Z",
            "Title Z-A",
        ])
        self.sort_filter.currentTextChanged.connect(
            self.populate_notes
        )

        self.notes_list = QListWidget()
        self.notes_list.setObjectName("notesList")
        self.notes_list.currentItemChanged.connect(
            self.select_note
        )

        self.new_button = QPushButton("+ New Note")
        self.new_button.clicked.connect(
            self.create_new_note
        )

        left_panel.addWidget(self.search_input)
        left_panel.addWidget(self.category_filter)
        left_panel.addWidget(self.sort_filter)
        left_panel.addWidget(self.notes_list, 1)
        left_panel.addWidget(self.new_button)

        # Right panel
        right_widget = QWidget()
        right_panel = QVBoxLayout(right_widget)
        right_panel.setContentsMargins(0, 0, 0, 0)
        right_panel.setSpacing(10)

        self.note_title = QLineEdit()
        self.note_title.setPlaceholderText("Note title")

        self.note_category = QComboBox()
        self.note_category.addItems(self.CATEGORIES)

        self.note_content = QTextEdit()
        self.note_content.setPlaceholderText(
            "Start writing your note..."
        )

        self.note_content.textChanged.connect(
            self.update_editor_statistics
        )

        self.note_title.textChanged.connect(
            self.update_editor_statistics
        )

        right_panel.addWidget(QLabel("Title"))
        right_panel.addWidget(self.note_title)

        right_panel.addWidget(QLabel("Category"))
        right_panel.addWidget(self.note_category)

        right_panel.addWidget(QLabel("Content"))
        right_panel.addWidget(self.note_content, 1)

        statistics_layout = QHBoxLayout()

        self.word_count_label = QLabel("Words: 0")
        self.character_count_label = QLabel("Characters: 0")

        statistics_layout.addWidget(self.word_count_label)
        statistics_layout.addWidget(self.character_count_label)
        statistics_layout.addStretch()

        right_panel.addLayout(statistics_layout)

        button_layout = QHBoxLayout()

        self.save_button = QPushButton("Save Note")
        self.save_button.clicked.connect(
            self.save_current_note
        )

        self.delete_button = QPushButton("Delete Note")
        self.delete_button.clicked.connect(
            self.delete_current_note
        )

        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.delete_button)

        right_panel.addLayout(button_layout)

        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([260, 600])

        main_layout.addWidget(splitter, 1)

        self.status_label = QLabel(
            "Notes are stored locally on this computer."
        )
        self.status_label.setObjectName("notesStatus")

        main_layout.addWidget(self.status_label)

        self.delete_button.setEnabled(False)

    # ==========================================
    # LOAD AND SAVE DATA
    # ==========================================

    def load_notes(self):

        if not self.notes_file.exists():
            self.notes = []
            return

        try:

            with self.notes_file.open(
                "r",
                encoding="utf-8"
            ) as file:
                data = json.load(file)

            self.notes = (
                data if isinstance(data, list) else []
            )

            # Support notes created before categories existed.
            for note in self.notes:

                if not isinstance(note, dict):
                    continue

                if note.get("category") not in self.CATEGORIES:
                    note["category"] = "General"

        except (OSError, json.JSONDecodeError):

            self.notes = []

    def write_notes(self):

        temporary_file = self.notes_file.with_suffix(".tmp")

        try:

            with temporary_file.open(
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.notes,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            temporary_file.replace(self.notes_file)
            return True

        except OSError as error:

            QMessageBox.warning(
                self,
                "Save Failed",
                f"Could not save your notes:\n{error}"
            )

            return False

    # ==========================================
    # POPULATE NOTE LIST
    # ==========================================

    def populate_notes(self, *args):

        selected_id = self.current_note_id
        search_text = self.search_input.text().strip().lower()
        selected_category = self.category_filter.currentText()
        sort_option = self.sort_filter.currentText()

        filtered_notes = []

        for note in self.notes:

            if not isinstance(note, dict):
                continue

            title = str(note.get("title", "Untitled"))
            content = str(note.get("content", ""))
            category = note.get("category", "General")

            searchable = f"{title} {content} {category}".lower()

            if search_text and search_text not in searchable:
                continue

            if (
                selected_category != "All Categories"
                and category != selected_category
            ):
                continue

            filtered_notes.append(note)

        if sort_option == "Newest First":

            filtered_notes.sort(
                key=lambda item: item.get("updated", ""),
                reverse=True
            )

        elif sort_option == "Oldest First":

            filtered_notes.sort(
                key=lambda item: item.get("updated", "")
            )

        elif sort_option == "Title A-Z":

            filtered_notes.sort(
                key=lambda item: item.get("title", "").lower()
            )

        elif sort_option == "Title Z-A":

            filtered_notes.sort(
                key=lambda item: item.get("title", "").lower(),
                reverse=True
            )

        self.notes_list.blockSignals(True)
        self.notes_list.clear()

        selected_item = None

        for note in filtered_notes:

            title = note.get("title", "Untitled")
            category = note.get("category", "General")

            item = QListWidgetItem(
                f"{title or 'Untitled'}\n{category}"
            )

            item.setData(
                Qt.ItemDataRole.UserRole,
                note.get("id")
            )

            self.notes_list.addItem(item)

            if note.get("id") == selected_id:
                selected_item = item

        if selected_item:
            self.notes_list.setCurrentItem(selected_item)

        self.notes_list.blockSignals(False)

        if not filtered_notes:

            self.status_label.setText(
                "No notes match the current search or category."
            )

    # ==========================================
    # SELECT NOTE
    # ==========================================

    def select_note(self, current, previous):

        if current is None:
            return

        note_id = current.data(
            Qt.ItemDataRole.UserRole
        )

        note = next(
            (
                item for item in self.notes
                if item.get("id") == note_id
            ),
            None
        )

        if note is None:
            return

        self.current_note_id = note_id

        self.note_title.setText(
            note.get("title", "")
        )

        self.note_content.setPlainText(
            note.get("content", "")
        )

        category = note.get("category", "General")

        if category not in self.CATEGORIES:
            category = "General"

        self.note_category.setCurrentText(category)

        self.delete_button.setEnabled(True)

        self.status_label.setText(
            f"Last updated: {note.get('updated', 'Unknown')}"
        )

        self.update_editor_statistics()

    # ==========================================
    # CREATE NEW NOTE
    # ==========================================

    def create_new_note(self):

        if self.current_note_id:

            if not self.save_current_note():
                return

        self.current_note_id = None

        self.notes_list.blockSignals(True)
        self.notes_list.clearSelection()
        self.notes_list.setCurrentItem(None)
        self.notes_list.blockSignals(False)

        self.note_title.clear()
        self.note_content.clear()
        self.note_category.setCurrentText("General")

        self.delete_button.setEnabled(False)

        self.status_label.setText(
            "New note – remember to save your changes."
        )

        self.note_title.setFocus()

    # ==========================================
    # SAVE NOTE
    # ==========================================

    def save_current_note(self):

        title = self.note_title.text().strip()
        content = self.note_content.toPlainText().strip()
        category = self.note_category.currentText()

        if not title and not content:

            self.status_label.setText(
                "Nothing to save."
            )

            return True

        if not title:
            title = "Untitled Note"

        now = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        note = next(
            (
                item for item in self.notes
                if item.get("id") == self.current_note_id
            ),
            None
        )

        if note is None:

            note = {
                "id": str(uuid.uuid4()),
                "created": now,
                "title": title,
                "content": content,
                "category": category,
                "updated": now,
            }

            self.notes.append(note)
            self.current_note_id = note["id"]

        else:

            note["title"] = title
            note["content"] = content
            note["category"] = category
            note["updated"] = now

        if not self.write_notes():
            return False

        self.delete_button.setEnabled(True)
        self.populate_notes()

        self.status_label.setText(
            f"Saved successfully at {now}"
        )

        return True

    # ==========================================
    # EDITOR STATISTICS
    # ==========================================

    def update_editor_statistics(self):

        content = self.note_content.toPlainText()
        title = self.note_title.text()

        combined_text = f"{title} {content}".strip()

        words = len(combined_text.split())
        characters = len(combined_text)

        self.word_count_label.setText(
            f"Words: {words}"
        )

        self.character_count_label.setText(
            f"Characters: {characters}"
        )

    # ==========================================
    # DELETE NOTE
    # ==========================================

    def delete_current_note(self):

        if not self.current_note_id:

            QMessageBox.information(
                self,
                "Novux Notes",
                "Select a saved note first."
            )

            return

        confirmation = QMessageBox.question(
            self,
            "Delete Note",
            "Are you sure you want to delete this note?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        original_notes = self.notes

        self.notes = [
            note for note in self.notes
            if note.get("id") != self.current_note_id
        ]

        if not self.write_notes():

            self.notes = original_notes
            return

        self.current_note_id = None

        self.note_title.clear()
        self.note_content.clear()
        self.note_category.setCurrentText("General")

        self.delete_button.setEnabled(False)

        self.populate_notes()

        self.status_label.setText(
            "Note deleted."
        )
