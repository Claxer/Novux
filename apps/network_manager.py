import json
import uuid

from datetime import datetime
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QLineEdit, QListWidget,
    QListWidgetItem, QMessageBox, QApplication,
    QCheckBox
)


class ClipboardManager(QWidget):

    MAX_HISTORY = 100

    def __init__(self):
        super().__init__()

        self.setObjectName("clipboardManager")
        self.setWindowTitle("Novux Clipboard Manager")
        self.setMinimumSize(650, 500)

        self.data_directory = Path(__file__).resolve().parent.parent / "data"
        self.data_directory.mkdir(parents=True, exist_ok=True)
        self.data_file = self.data_directory / "clipboard_history.json"

        self.history = []
        self.capture_enabled = True
        self.copying_existing = False
        self.clipboard = QApplication.clipboard()

        self.load_history()
        self.setup_ui()

        self.clipboard.dataChanged.connect(self.capture_clipboard)
        self.refresh_history()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 22, 22, 22)
        layout.setSpacing(14)

        title = QLabel("Clipboard Manager")
        title.setObjectName("clipboardTitle")
        subtitle = QLabel("Manage, favorite and reuse copied text.")
        subtitle.setObjectName("clipboardSubtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        status_row = QHBoxLayout()
        self.status_label = QLabel()
        self.status_label.setObjectName("clipboardStatus")

        self.capture_button = QPushButton("Pause Capture")
        self.capture_button.clicked.connect(self.toggle_capture)

        status_row.addWidget(self.status_label)
        status_row.addStretch()
        status_row.addWidget(self.capture_button)
        layout.addLayout(status_row)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search clipboard history...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(self.refresh_history)
        layout.addWidget(self.search_input)

        self.favorites_only = QCheckBox("Show favorites only")
        self.favorites_only.stateChanged.connect(self.refresh_history)
        layout.addWidget(self.favorites_only)

        self.history_list = QListWidget()
        self.history_list.setObjectName("clipboardHistory")
        self.history_list.itemDoubleClicked.connect(self.copy_selected)
        layout.addWidget(self.history_list, 1)

        self.empty_label = QLabel("No clipboard entries found.")
        self.empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.empty_label.setObjectName("clipboardEmpty")
        layout.addWidget(self.empty_label)

        footer = QHBoxLayout()

        self.copy_button = QPushButton("Copy Selected")
        self.copy_button.clicked.connect(self.copy_selected)

        self.favorite_button = QPushButton("Favorite / Unfavorite")
        self.favorite_button.clicked.connect(self.toggle_favorite)

        self.delete_button = QPushButton("Delete Selected")
        self.delete_button.clicked.connect(self.delete_selected)

        self.clear_button = QPushButton("Clear History")
        self.clear_button.clicked.connect(self.clear_history)

        footer.addWidget(self.copy_button)
        footer.addWidget(self.favorite_button)
        footer.addWidget(self.delete_button)
        footer.addStretch()
        footer.addWidget(self.clear_button)
        layout.addLayout(footer)

        self.update_status()

    def load_history(self):
        if not self.data_file.exists():
            return

        try:
            with self.data_file.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if isinstance(data, list):
                self.history = data[:self.MAX_HISTORY]

            for entry in self.history:
                entry.setdefault("favorite", False)

        except (OSError, json.JSONDecodeError):
            self.history = []

    def save_history(self):
        temporary_file = self.data_file.with_suffix(".tmp")

        try:
            with temporary_file.open("w", encoding="utf-8") as file:
                json.dump(self.history, file, indent=4, ensure_ascii=False)

            temporary_file.replace(self.data_file)
            return True

        except OSError as error:
            QMessageBox.warning(
                self, "Save Error",
                f"Could not save clipboard history:\n{error}"
            )
            return False

    def capture_clipboard(self):
        if not self.capture_enabled or self.copying_existing:
            return

        text = self.clipboard.text()

        if not text or not text.strip():
            return

        text = text.strip()

        if self.history and self.history[0].get("content") == text:
            return

        self.history.insert(0, {
            "id": str(uuid.uuid4()),
            "content": text,
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "favorite": False
        })

        self.history = self.history[:self.MAX_HISTORY]
        self.save_history()
        self.refresh_history()

    def refresh_history(self, *_):
        search_text = self.search_input.text().lower()
        show_favorites = self.favorites_only.isChecked()

        self.history_list.clear()

        for entry in self.history:
            content = entry.get("content", "")
            favorite = entry.get("favorite", False)

            if search_text not in content.lower():
                continue

            if show_favorites and not favorite:
                continue

            preview = content.replace("\n", " ")
            if len(preview) > 100:
                preview = preview[:100] + "..."

            marker = "★ " if favorite else ""
            item = QListWidgetItem(
                f"{marker}{preview}\nCopied: {entry.get('created_at', 'Unknown')}"
            )
            item.setData(Qt.ItemDataRole.UserRole, entry.get("id"))
            item.setToolTip(content)
            self.history_list.addItem(item)

        self.empty_label.setVisible(self.history_list.count() == 0)
        self.update_status()

    def get_selected_entry(self):
        item = self.history_list.currentItem()
        if item is None:
            return None

        entry_id = item.data(Qt.ItemDataRole.UserRole)

        return next(
            (entry for entry in self.history if entry.get("id") == entry_id),
            None
        )

    def copy_selected(self, *_):
        entry = self.get_selected_entry()

        if entry is None:
            QMessageBox.information(
                self, "Clipboard Manager", "Please select an entry first."
            )
            return

        self.copying_existing = True
        try:
            self.clipboard.setText(entry.get("content", ""))
        finally:
            self.copying_existing = False

        self.update_status("Copied selected entry.")

    def toggle_favorite(self):
        entry = self.get_selected_entry()

        if entry is None:
            QMessageBox.information(
                self, "Clipboard Manager", "Please select an entry first."
            )
            return

        entry["favorite"] = not entry.get("favorite", False)
        self.save_history()
        self.refresh_history()

        self.update_status(
            "Added to favorites." if entry["favorite"]
            else "Removed from favorites."
        )

    def delete_selected(self):
        entry = self.get_selected_entry()

        if entry is None:
            QMessageBox.information(
                self, "Clipboard Manager", "Please select an entry first."
            )
            return

        self.history = [
            item for item in self.history
            if item.get("id") != entry.get("id")
        ]

        self.save_history()
        self.refresh_history()
        self.update_status("Entry deleted.")

    def clear_history(self):
        if not self.history:
            return

        answer = QMessageBox.question(
            self,
            "Clear Clipboard History",
            "Delete all clipboard entries, including favorites?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.history.clear()
        self.save_history()
        self.refresh_history()
        self.update_status("Clipboard history cleared.")

    def toggle_capture(self):
        self.capture_enabled = not self.capture_enabled
        self.capture_button.setText(
            "Pause Capture" if self.capture_enabled else "Resume Capture"
        )
        self.update_status()

    def update_status(self, message=None):
        if message:
            self.status_label.setText(message)
            return

        favorites = sum(1 for entry in self.history if entry.get("favorite"))

        state = "Capture Active" if self.capture_enabled else "Capture Paused"
        self.status_label.setText(
            f"{state} | {len(self.history)} entries | {favorites} favorites"
        )

    def closeEvent(self, event):
        try:
            self.clipboard.dataChanged.disconnect(self.capture_clipboard)
        except (RuntimeError, TypeError):
            pass

        super().closeEvent(event)
