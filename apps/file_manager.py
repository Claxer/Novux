import os
import json

from pathlib import Path

from PySide6.QtCore import QDir, QUrl, Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QTreeView,
    QFileSystemModel,
    QMessageBox,
    QInputDialog,
    QComboBox,
)

from apps.file_manager_tools.file_operations import FileOperations
from apps.file_manager_tools.file_properties import show_file_properties
from apps.file_manager_tools.file_context_menu import show_context_menu
from apps.file_manager_tools.file_search import find_files


class FileManager(QWidget):

    FILE_FILTERS = {
        "All Items": [],
        "Images": [
            "*.png", "*.jpg", "*.jpeg", "*.gif",
            "*.bmp", "*.webp", "*.svg",
        ],
        "Documents": [
            "*.txt", "*.pdf", "*.doc", "*.docx",
            "*.xls", "*.xlsx", "*.ppt", "*.pptx",
            "*.rtf", "*.odt",
        ],
        "Videos": [
            "*.mp4", "*.mkv", "*.avi", "*.mov",
            "*.wmv", "*.webm",
        ],
        "Audio": [
            "*.mp3", "*.wav", "*.flac", "*.aac",
            "*.ogg", "*.m4a",
        ],
        "Archives": [
            "*.zip", "*.rar", "*.7z", "*.tar",
            "*.gz",
        ],
    }

    def __init__(self):

        super().__init__()

        self.setObjectName("fileManager")
        self.setWindowTitle("Novux File Manager")
        self.setMinimumSize(750, 500)

        self.current_directory = os.path.expanduser("~")

        self.history = [self.current_directory]
        self.history_index = 0

        self.clipboard_path = None
        self.clipboard_operation = None

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )

        self.bookmarks_file = (
            self.data_directory / "file_manager_bookmarks.json"
        )

        self.bookmarks = self.load_bookmarks()

        self.setup_ui()

        self.navigate_to(
            self.current_directory,
            add_history=False
        )

        self.refresh_bookmark_combo()

    # ==========================================
    # MAIN INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 18, 20, 18)
        main_layout.setSpacing(12)

        self.title = QLabel("NOVUX FILE MANAGER")
        self.title.setObjectName("fileManagerTitle")

        self.subtitle = QLabel(
            "Browse and manage files and folders on your computer."
        )
        self.subtitle.setObjectName("fileManagerSubtitle")

        main_layout.addWidget(self.title)
        main_layout.addWidget(self.subtitle)

        # Navigation
        navigation_layout = QHBoxLayout()
        navigation_layout.setSpacing(8)

        self.back_button = QPushButton("←")
        self.back_button.setToolTip("Go Back")
        self.back_button.clicked.connect(self.go_back)

        self.forward_button = QPushButton("→")
        self.forward_button.setToolTip("Go Forward")
        self.forward_button.clicked.connect(self.go_forward)

        self.up_button = QPushButton("↑")
        self.up_button.setToolTip("Go to Parent Folder")
        self.up_button.clicked.connect(self.go_up)

        self.refresh_button = QPushButton("Refresh")
        self.refresh_button.clicked.connect(
            self.refresh_directory
        )

        self.new_folder_button = QPushButton("+ Folder")
        self.new_folder_button.clicked.connect(
            self.create_folder
        )

        self.new_file_button = QPushButton("+ File")
        self.new_file_button.clicked.connect(
            self.create_file
        )

        self.search_button = QPushButton("Search")
        self.search_button.clicked.connect(
            self.search_items
        )

        for button in (
            self.back_button,
            self.forward_button,
            self.up_button,
            self.refresh_button,
            self.new_folder_button,
            self.new_file_button,
            self.search_button,
        ):
            navigation_layout.addWidget(button)

        main_layout.addLayout(navigation_layout)

        # Bookmarks
        bookmark_layout = QHBoxLayout()
        bookmark_layout.setSpacing(8)

        bookmark_label = QLabel("BOOKMARKS")
        bookmark_label.setObjectName("fileManagerLocation")

        self.bookmark_combo = QComboBox()
        self.bookmark_combo.setObjectName(
            "fileManagerBookmarks"
        )
        self.bookmark_combo.setMinimumWidth(180)
        self.bookmark_combo.currentIndexChanged.connect(
            self.open_bookmark
        )

        self.add_bookmark_button = QPushButton("+ Bookmark")
        self.add_bookmark_button.setToolTip(
            "Bookmark the current folder"
        )
        self.add_bookmark_button.clicked.connect(
            self.add_bookmark
        )

        self.remove_bookmark_button = QPushButton("Remove")
        self.remove_bookmark_button.setToolTip(
            "Remove the selected bookmark"
        )
        self.remove_bookmark_button.clicked.connect(
            self.remove_bookmark
        )

        bookmark_layout.addWidget(bookmark_label)
        bookmark_layout.addWidget(self.bookmark_combo, 1)
        bookmark_layout.addWidget(self.add_bookmark_button)
        bookmark_layout.addWidget(self.remove_bookmark_button)

        main_layout.addLayout(bookmark_layout)

        # Path
        self.path_input = QLineEdit()
        self.path_input.setObjectName("fileManagerPath")
        self.path_input.setPlaceholderText(
            "Enter a directory path..."
        )
        self.path_input.returnPressed.connect(
            self.navigate_from_input
        )

        main_layout.addWidget(self.path_input)

        self.location_label = QLabel()
        self.location_label.setObjectName(
            "fileManagerLocation"
        )
        main_layout.addWidget(self.location_label)

        # Filters and sorting
        options_layout = QHBoxLayout()

        self.type_filter = QComboBox()
        self.type_filter.addItems([
            "All Items",
            "Folders Only",
            "Files Only",
            "Images",
            "Documents",
            "Videos",
            "Audio",
            "Archives",
        ])
        self.type_filter.currentTextChanged.connect(
            self.apply_file_filter
        )

        self.sort_filter = QComboBox()
        self.sort_filter.addItems([
            "Name A-Z",
            "Name Z-A",
            "Largest First",
            "Smallest First",
            "Type",
            "Date Modified",
        ])
        self.sort_filter.currentTextChanged.connect(
            self.apply_sort
        )

        options_layout.addWidget(QLabel("Show:"))
        options_layout.addWidget(self.type_filter)
        options_layout.addSpacing(12)
        options_layout.addWidget(QLabel("Sort by:"))
        options_layout.addWidget(self.sort_filter)
        options_layout.addStretch()

        main_layout.addLayout(options_layout)

        # File system model
        self.file_model = QFileSystemModel(self)

        self.file_model.setFilter(
            QDir.Filter.AllEntries |
            QDir.Filter.NoDotAndDotDot
        )

        self.file_model.setRootPath(QDir.rootPath())
        self.file_model.setNameFilterDisables(False)

        # File tree
        self.file_view = QTreeView()
        self.file_view.setObjectName("fileManagerTree")
        self.file_view.setModel(self.file_model)

        self.file_view.setRootIndex(
            self.file_model.index(self.current_directory)
        )

        self.file_view.setAlternatingRowColors(True)
        self.file_view.setSortingEnabled(True)

        self.file_view.setSelectionMode(
            QTreeView.SelectionMode.SingleSelection
        )

        self.file_view.setSelectionBehavior(
            QTreeView.SelectionBehavior.SelectRows
        )

        self.file_view.setColumnWidth(0, 300)
        self.file_view.setColumnWidth(1, 100)
        self.file_view.setColumnWidth(2, 150)

        self.file_view.doubleClicked.connect(
            self.open_selected_item
        )

        self.file_view.setContextMenuPolicy(
            Qt.ContextMenuPolicy.CustomContextMenu
        )

        self.file_view.customContextMenuRequested.connect(
            self.open_context_menu
        )

        main_layout.addWidget(self.file_view, 1)

        self.status_label = QLabel()
        self.status_label.setObjectName("fileManagerStatus")
        main_layout.addWidget(self.status_label)

        self.apply_sort()

    # ==========================================
    # BOOKMARK STORAGE
    # ==========================================

    def load_bookmarks(self):

        self.data_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.bookmarks_file.exists():
            return []

        try:

            with self.bookmarks_file.open(
                "r",
                encoding="utf-8"
            ) as file:

                bookmarks = json.load(file)

            if not isinstance(bookmarks, list):
                return []

            valid_bookmarks = []

            for path in bookmarks:

                if (
                    isinstance(path, str)
                    and path
                    and path not in valid_bookmarks
                ):
                    valid_bookmarks.append(path)

            return valid_bookmarks

        except (OSError, json.JSONDecodeError):

            return []

    def save_bookmarks(self):

        self.data_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        temporary_file = self.bookmarks_file.with_suffix(".tmp")

        try:

            with temporary_file.open(
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.bookmarks,
                    file,
                    indent=4
                )

            os.replace(
                temporary_file,
                self.bookmarks_file
            )

            return True

        except OSError as error:

            QMessageBox.warning(
                self,
                "Bookmark Error",
                f"Unable to save bookmarks:\n{error}"
            )

            try:
                if temporary_file.exists():
                    temporary_file.unlink()
            except OSError:
                pass

            return False

    # ==========================================
    # BOOKMARK LIST
    # ==========================================

    def refresh_bookmark_combo(self):

        self.bookmark_combo.blockSignals(True)
        self.bookmark_combo.clear()

        self.bookmark_combo.addItem(
            "Select a bookmarked folder...",
            None
        )

        for path in self.bookmarks:

            folder_name = os.path.basename(
                os.path.normpath(path)
            )

            if not folder_name:
                folder_name = path

            self.bookmark_combo.addItem(
                folder_name,
                path
            )

            index = self.bookmark_combo.count() - 1

            self.bookmark_combo.setItemData(
                index,
                path,
                Qt.ItemDataRole.ToolTipRole
            )

        self.bookmark_combo.setCurrentIndex(0)
        self.bookmark_combo.blockSignals(False)

        self.remove_bookmark_button.setEnabled(
            bool(self.bookmarks)
        )

    def add_bookmark(self):

        path = os.path.abspath(self.current_directory)

        if path in self.bookmarks:

            QMessageBox.information(
                self,
                "Bookmark",
                "This folder is already bookmarked."
            )

            return

        self.bookmarks.append(path)

        if self.save_bookmarks():

            self.refresh_bookmark_combo()

            self.status_label.setText(
                f"Bookmarked folder: {path}"
            )

    def open_bookmark(self, index):

        if index <= 0:
            return

        path = self.bookmark_combo.itemData(index)

        if not path:
            return

        if not os.path.isdir(path):

            QMessageBox.warning(
                self,
                "Bookmark Unavailable",
                "This bookmarked folder no longer exists."
            )

            self.bookmark_combo.setCurrentIndex(0)
            return

        self.navigate_to(path)

    def remove_bookmark(self):

        index = self.bookmark_combo.currentIndex()

        if index <= 0:

            QMessageBox.information(
                self,
                "Remove Bookmark",
                "Select a bookmarked folder first."
            )

            return

        path = self.bookmark_combo.itemData(index)

        if path not in self.bookmarks:
            return

        folder_name = os.path.basename(
            os.path.normpath(path)
        )

        confirmation = QMessageBox.question(
            self,
            "Remove Bookmark",
            f"Remove '{folder_name}' from your bookmarks?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        self.bookmarks.remove(path)

        if self.save_bookmarks():

            self.refresh_bookmark_combo()

            self.status_label.setText(
                f"Bookmark removed: {folder_name}"
            )

    # ==========================================
    # DIRECTORY NAVIGATION
    # ==========================================

    def navigate_to(self, path, add_history=True):

        path = os.path.abspath(
            os.path.expanduser(path)
        )

        if not os.path.isdir(path):

            QMessageBox.warning(
                self,
                "Invalid Directory",
                "The selected directory does not exist."
            )

            return

        self.current_directory = path

        self.file_view.setRootIndex(
            self.file_model.index(path)
        )

        self.path_input.setText(path)

        self.location_label.setText(
            f"LOCATION: {path}"
        )

        if add_history:

            self.history = self.history[
                :self.history_index + 1
            ]

            self.history.append(path)
            self.history_index += 1

        self.update_navigation_buttons()
        self.update_directory_summary()

    def navigate_from_input(self):

        path = (
            self.path_input.text()
            .strip()
            .strip('"')
        )

        if path:
            self.navigate_to(path)

    def go_back(self):

        if self.history_index > 0:

            self.history_index -= 1

            self.navigate_to(
                self.history[self.history_index],
                add_history=False
            )

    def go_forward(self):

        if self.history_index < len(self.history) - 1:

            self.history_index += 1

            self.navigate_to(
                self.history[self.history_index],
                add_history=False
            )

    def go_up(self):

        parent_directory = os.path.dirname(
            self.current_directory
        )

        if parent_directory != self.current_directory:
            self.navigate_to(parent_directory)

    def refresh_directory(self):

        self.file_view.setRootIndex(
            self.file_model.index(self.current_directory)
        )

        self.update_directory_summary()

    def update_navigation_buttons(self):

        self.back_button.setEnabled(
            self.history_index > 0
        )

        self.forward_button.setEnabled(
            self.history_index < len(self.history) - 1
        )

        self.up_button.setEnabled(
            os.path.dirname(self.current_directory)
            != self.current_directory
        )

    # ==========================================
    # FILE TYPE FILTERING
    # ==========================================

    def apply_file_filter(self, filter_name):

        if filter_name == "Folders Only":

            self.file_model.setNameFilters([])
            self.file_model.setFilter(
                QDir.Filter.Dirs |
                QDir.Filter.NoDotAndDotDot
            )

        elif filter_name == "Files Only":

            self.file_model.setNameFilters([])
            self.file_model.setFilter(
                QDir.Filter.Files |
                QDir.Filter.NoDotAndDotDot
            )

        elif filter_name == "All Items":

            self.file_model.setNameFilters([])
            self.file_model.setFilter(
                QDir.Filter.AllEntries |
                QDir.Filter.NoDotAndDotDot
            )

        else:

            self.file_model.setFilter(
                QDir.Filter.AllEntries |
                QDir.Filter.NoDotAndDotDot
            )

            self.file_model.setNameFilters(
                self.FILE_FILTERS.get(filter_name, [])
            )

        self.file_view.setRootIndex(
            self.file_model.index(self.current_directory)
        )

        self.update_directory_summary()

    # ==========================================
    # SORTING
    # ==========================================

    def apply_sort(self, *args):

        sort_option = self.sort_filter.currentText()

        if sort_option == "Name A-Z":

            self.file_view.sortByColumn(
                0,
                Qt.SortOrder.AscendingOrder
            )

        elif sort_option == "Name Z-A":

            self.file_view.sortByColumn(
                0,
                Qt.SortOrder.DescendingOrder
            )

        elif sort_option == "Largest First":

            self.file_view.sortByColumn(
                1,
                Qt.SortOrder.DescendingOrder
            )

        elif sort_option == "Smallest First":

            self.file_view.sortByColumn(
                1,
                Qt.SortOrder.AscendingOrder
            )

        elif sort_option == "Type":

            self.file_view.sortByColumn(
                2,
                Qt.SortOrder.AscendingOrder
            )

        elif sort_option == "Date Modified":

            self.file_view.sortByColumn(
                3,
                Qt.SortOrder.DescendingOrder
            )

    # ==========================================
    # DIRECTORY SUMMARY
    # ==========================================

    def update_directory_summary(self):

        folder_count = 0
        file_count = 0

        try:

            with os.scandir(self.current_directory) as entries:

                for entry in entries:

                    try:

                        if entry.is_dir(follow_symlinks=False):
                            folder_count += 1

                        elif entry.is_file(follow_symlinks=False):
                            file_count += 1

                    except OSError:
                        continue

            self.status_label.setText(
                f"{folder_count} folders  |  "
                f"{file_count} files  |  "
                f"{self.current_directory}"
            )

        except OSError as error:

            self.status_label.setText(
                f"Unable to read directory: {error}"
            )

    # ==========================================
    # SELECTED ITEM
    # ==========================================

    def get_selected_path(self):

        index = self.file_view.currentIndex()

        if not index.isValid():
            return None

        return self.file_model.filePath(index)

    # ==========================================
    # CREATE FOLDER
    # ==========================================

    def create_folder(self):

        name, accepted = QInputDialog.getText(
            self,
            "Create Folder",
            "Enter folder name:"
        )

        if not accepted:
            return

        name = name.strip()

        if not name:
            return

        try:

            FileOperations.create_folder(
                self.current_directory,
                name
            )

            self.refresh_directory()

            self.status_label.setText(
                f"Folder created: {name}"
            )

        except (OSError, ValueError) as error:

            QMessageBox.warning(
                self,
                "Create Folder",
                str(error)
            )

    # ==========================================
    # CREATE FILE
    # ==========================================

    def create_file(self):

        name, accepted = QInputDialog.getText(
            self,
            "Create File",
            "Enter file name (example: notes.txt):"
        )

        if not accepted:
            return

        name = name.strip()

        if not name:
            return

        try:

            FileOperations.create_file(
                self.current_directory,
                name
            )

            self.refresh_directory()

            self.status_label.setText(
                f"File created: {name}"
            )

        except (OSError, ValueError) as error:

            QMessageBox.warning(
                self,
                "Create File",
                str(error)
            )

    # ==========================================
    # RENAME
    # ==========================================

    def rename_item(self):

        path = self.get_selected_path()

        if not path:
            return

        old_name = os.path.basename(path)

        new_name, accepted = QInputDialog.getText(
            self,
            "Rename",
            "Enter new name:",
            text=old_name
        )

        if not accepted:
            return

        new_name = new_name.strip()

        if not new_name or new_name in (".", ".."):
            return

        if (
            os.path.basename(new_name) != new_name
            or "/" in new_name
            or "\\" in new_name
            or (
                os.name == "nt"
                and any(
                    char in '<>:"|?*'
                    for char in new_name
                )
            )
        ):

            QMessageBox.warning(
                self,
                "Invalid Name",
                "Enter a valid file or folder name."
            )

            return

        try:

            FileOperations.rename(path, new_name)
            self.refresh_directory()

            self.status_label.setText(
                f"Renamed to: {new_name}"
            )

        except (OSError, ValueError) as error:

            QMessageBox.warning(
                self,
                "Rename Failed",
                str(error)
            )

    # ==========================================
    # COPY AND CUT
    # ==========================================

    def copy_item(self):

        path = self.get_selected_path()

        if not path:
            return

        self.clipboard_path = path
        self.clipboard_operation = "copy"

        self.status_label.setText(
            f"Copied: {os.path.basename(path)}"
        )

    def cut_item(self):

        path = self.get_selected_path()

        if not path:
            return

        self.clipboard_path = path
        self.clipboard_operation = "cut"

        self.status_label.setText(
            f"Ready to move: {os.path.basename(path)}"
        )

    # ==========================================
    # PASTE
    # ==========================================

    def paste_item(self):

        if not self.clipboard_path:
            return

        source = self.clipboard_path

        if not os.path.exists(source):

            QMessageBox.warning(
                self,
                "Paste",
                "The original item no longer exists."
            )

            self.clipboard_path = None
            self.clipboard_operation = None
            return

        try:

            if self.clipboard_operation == "copy":

                FileOperations.copy(
                    source,
                    self.current_directory
                )

            elif self.clipboard_operation == "cut":

                FileOperations.move(
                    source,
                    self.current_directory
                )

                self.clipboard_path = None
                self.clipboard_operation = None

            self.refresh_directory()

            self.status_label.setText(
                "Paste completed successfully."
            )

        except (OSError, ValueError) as error:

            QMessageBox.warning(
                self,
                "Paste Failed",
                str(error)
            )

    # ==========================================
    # DELETE
    # ==========================================

    def delete_item(self):

        path = self.get_selected_path()

        if not path:
            return

        name = os.path.basename(path)

        confirmation = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to permanently delete '{name}'?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if confirmation != QMessageBox.StandardButton.Yes:
            return

        try:

            FileOperations.delete(path)
            self.refresh_directory()

            self.status_label.setText(
                f"Deleted: {name}"
            )

        except (OSError, ValueError) as error:

            QMessageBox.warning(
                self,
                "Delete Failed",
                str(error)
            )

    # ==========================================
    # FILE PROPERTIES
    # ==========================================

    def show_properties(self):

        path = self.get_selected_path()

        if path:
            show_file_properties(self, path)

    # ==========================================
    # SEARCH
    # ==========================================

    def search_items(self):

        search_term, accepted = QInputDialog.getText(
            self,
            "Search Files",
            "Enter a file or folder name:"
        )

        if not accepted or not search_term.strip():
            return

        try:

            results = find_files(
                self.current_directory,
                search_term.strip()
            )

        except (OSError, ValueError) as error:

            QMessageBox.warning(
                self,
                "Search Failed",
                str(error)
            )

            return

        if not results:

            QMessageBox.information(
                self,
                "Search Results",
                "No matching files or folders were found."
            )

            return

        selected, accepted = QInputDialog.getItem(
            self,
            "Search Results",
            f"Found {len(results)} matching item(s):",
            results,
            0,
            False
        )

        if accepted and selected:

            if os.path.isdir(selected):

                self.navigate_to(selected)

            else:

                success = QDesktopServices.openUrl(
                    QUrl.fromLocalFile(selected)
                )

                if not success:

                    QMessageBox.warning(
                        self,
                        "Open File",
                        "Unable to open the selected file."
                    )

    # ==========================================
    # RIGHT-CLICK CONTEXT MENU
    # ==========================================

    def open_context_menu(self, position):

        index = self.file_view.indexAt(position)

        if not index.isValid():
            return

        self.file_view.setCurrentIndex(index)

        path = self.get_selected_path()

        if not path:
            return

        callbacks = {
            "open": lambda: self.open_selected_item(index),
            "rename": self.rename_item,
            "copy": self.copy_item,
            "cut": self.cut_item,
            "paste": self.paste_item,
            "properties": self.show_properties,
            "delete": self.delete_item,
        }

        show_context_menu(
            self,
            self.file_view.viewport().mapToGlobal(position),
            path,
            callbacks
        )

    # ==========================================
    # FILE AND FOLDER OPENING
    # ==========================================

    def open_selected_item(self, index):

        if not index.isValid():
            return

        path = self.file_model.filePath(index)

        if os.path.isdir(path):

            self.navigate_to(path)

        elif os.path.isfile(path):

            success = QDesktopServices.openUrl(
                QUrl.fromLocalFile(path)
            )

            if success:

                self.status_label.setText(
                    f"Opened file: {os.path.basename(path)}"
                )

            else:

                self.status_label.setText(
                    "Unable to open the selected file."
                )
