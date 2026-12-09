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
)


class NovuxNotes(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("novuxNotes")
        self.setWindowTitle("Novux Notes")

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
            "Create and organize your personal notes."
        )
        subtitle.setObjectName("notesSubtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        content_layout = QHBoxLayout()
        content_layout.setSpacing(12)

        # Left panel: note list
        left_panel = QVBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search your notes..."
        )
        self.search_input.setClearButtonEnabled(True)

        self.search_input.textChanged.connect(
            self.populate_notes
        )

        left_panel.addWidget(self.search_input)

        self.notes_list = QListWidget()
        self.notes_list.setObjectName("notesList")

        self.notes_list.currentItemChanged.connect(
            self.select_note
        )

        left_panel.addWidget(self.notes_list, 1)

        self.new_button = QPushButton("+ New Note")
        self.new_button.clicked.connect(
            self.create_new_note
        )

        left_panel.addWidget(self.new_button)

        # Right panel: note editor
        right_panel = QVBoxLayout()

        self.note_title = QLineEdit()
        self.note_title.setPlaceholderText(
            "Note title"
        )

        self.note_content = QTextEdit()
        self.note_content.setPlaceholderText(
            "Start writing your note..."
        )

        right_panel.addWidget(self.note_title)
        right_panel.addWidget(self.note_content, 1)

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

        splitter = QSplitter(Qt.Orientation.Horizontal)

        left_widget = QWidget()
        left_widget.setLayout(left_panel)

        right_widget = QWidget()
        right_widget.setLayout(right_panel)

        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        splitter.setSizes([240, 600])

        content_layout.addWidget(splitter)

        main_layout.addLayout(content_layout, 1)

        self.status_label = QLabel(
            "Notes are stored locally on this computer."
        )
        self.status_label.setObjectName("notesStatus")

        main_layout.addWidget(self.status_label)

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

            self.notes = data if isinstance(data, list) else []

        except (OSError, json.JSONDecodeError):
            self.notes = []

    def write_notes(self):

        try:
            temporary_file = self.notes_file.with_suffix(".tmp")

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

    def populate_notes(self, search_text=""):

        selected_id = self.current_note_id
        search_text = search_text.strip().lower()

        self.notes_list.blockSignals(True)
        self.notes_list.clear()

        for note in sorted(
            self.notes,
            key=lambda item: item.get("updated", ""),
            reverse=True
        ):

            title = note.get("title", "Untitled")
            content = note.get("content", "")

            searchable = f"{title} {content}".lower()

            if search_text and search_text not in searchable:
                continue

            item = QListWidgetItem(title or "Untitled")

            item.setData(
                Qt.ItemDataRole.UserRole,
                note.get("id")
            )

            self.notes_list.addItem(item)

            if note.get("id") == selected_id:
                self.notes_list.setCurrentItem(item)

        self.notes_list.blockSignals(False)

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

        self.status_label.setText(
            f"Last updated: {note.get('updated', 'Unknown')}"
        )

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
        self.note_title.setFocus()

        self.status_label.setText(
            "New note – remember to save your changes."
        )

    # ==========================================
    # SAVE NOTE
    # ==========================================

    def save_current_note(self):

        title = self.note_title.text().strip()
        content = self.note_content.toPlainText().strip()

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
                "updated": now,
            }

            self.notes.append(note)
            self.current_note_id = note["id"]

        else:

            note["title"] = title
            note["content"] = content
            note["updated"] = now

        if not self.write_notes():
            return False

        self.populate_notes()

        self.status_label.setText(
            f"Saved successfully at {now}"
        )

        return True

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

        self.notes = [
            note for note in self.notes
            if note.get("id") != self.current_note_id
        ]

        if not self.write_notes():
            self.load_notes()
            return

        self.current_note_id = None
        self.note_title.clear()
        self.note_content.clear()

        self.populate_notes()

        self.status_label.setText(
            "Note deleted."
        )
