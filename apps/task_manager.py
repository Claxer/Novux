import json
import uuid

from datetime import date, datetime
from pathlib import Path

from PySide6.QtCore import Qt, QDate
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QTextEdit,
    QListWidget,
    QListWidgetItem,
    QComboBox,
    QDateEdit,
    QMessageBox,
    QFrame,
)


class NovuxTaskManager(QWidget):

    def __init__(self):
        super().__init__()

        self.setObjectName("novuxTaskManager")
        self.setWindowTitle("Novux Task Manager")
        self.setMinimumSize(750, 550)

        self.data_directory = (
            Path(__file__).resolve().parent.parent / "data"
        )
        self.data_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        self.data_file = self.data_directory / "tasks.json"

        self.tasks = []
        self.current_task_id = None

        self.load_tasks()
        self.setup_ui()
        self.refresh_tasks()

    # ==========================================
    # USER INTERFACE
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(22, 22, 22, 22)
        main_layout.setSpacing(14)

        title = QLabel("Task Manager")
        title.setObjectName("taskManagerTitle")

        subtitle = QLabel(
            "Organize your work and keep track of your progress."
        )
        subtitle.setObjectName("taskManagerSubtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        # Statistics
        stats_layout = QHBoxLayout()

        self.total_label = QLabel("Total: 0")
        self.pending_label = QLabel("Pending: 0")
        self.completed_label = QLabel("Completed: 0")
        self.overdue_label = QLabel("Overdue: 0")
        self.progress_label = QLabel("Progress: 0%")

        for label in (
            self.total_label,
            self.pending_label,
            self.completed_label,
            self.overdue_label,
            self.progress_label,
        ):
            label.setObjectName("taskStat")
            stats_layout.addWidget(label)

        stats_layout.addStretch()
        main_layout.addLayout(stats_layout)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        main_layout.addWidget(separator)

        # Main content
        content_layout = QHBoxLayout()
        content_layout.setSpacing(16)

        # Left panel
        left_panel = QVBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search tasks...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(
            self.refresh_tasks
        )

        self.filter_combo = QComboBox()
        self.filter_combo.addItems([
            "All Tasks",
            "Pending",
            "Completed",
            "Overdue",
            "Due Today",
        ])
        self.filter_combo.currentTextChanged.connect(
            self.refresh_tasks
        )

        self.priority_filter = QComboBox()
        self.priority_filter.addItems([
            "All Priorities",
            "High",
            "Medium",
            "Low",
        ])
        self.priority_filter.currentTextChanged.connect(
            self.refresh_tasks
        )

        self.sort_combo = QComboBox()
        self.sort_combo.addItems([
            "Due Date",
            "Newest First",
            "Oldest First",
            "Priority",
            "Title A-Z",
        ])
        self.sort_combo.currentTextChanged.connect(
            self.refresh_tasks
        )

        self.task_list = QListWidget()
        self.task_list.setObjectName("taskList")
        self.task_list.currentItemChanged.connect(
            self.select_task
        )

        left_panel.addWidget(self.search_input)
        left_panel.addWidget(self.filter_combo)
        left_panel.addWidget(self.priority_filter)
        left_panel.addWidget(self.sort_combo)
        left_panel.addWidget(self.task_list, 1)

        # Right panel
        right_panel = QVBoxLayout()

        editor_title = QLabel("Task Details")
        editor_title.setObjectName("taskEditorTitle")
        right_panel.addWidget(editor_title)

        self.task_title_input = QLineEdit()
        self.task_title_input.setPlaceholderText("Task title")

        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText(
            "Enter task description..."
        )
        self.description_input.setMaximumHeight(110)

        self.priority_combo = QComboBox()
        self.priority_combo.addItems([
            "Low",
            "Medium",
            "High",
        ])

        self.due_date_input = QDateEdit()
        self.due_date_input.setCalendarPopup(True)
        self.due_date_input.setDisplayFormat("yyyy-MM-dd")
        self.due_date_input.setDate(QDate.currentDate())

        right_panel.addWidget(QLabel("Title"))
        right_panel.addWidget(self.task_title_input)

        right_panel.addWidget(QLabel("Description"))
        right_panel.addWidget(self.description_input)

        right_panel.addWidget(QLabel("Priority"))
        right_panel.addWidget(self.priority_combo)

        right_panel.addWidget(QLabel("Due Date"))
        right_panel.addWidget(self.due_date_input)

        right_panel.addStretch()

        self.new_button = QPushButton("New Task")
        self.new_button.clicked.connect(self.new_task)

        self.save_button = QPushButton("Save Task")
        self.save_button.clicked.connect(self.save_task)

        self.complete_button = QPushButton("Mark Completed")
        self.complete_button.clicked.connect(
            self.toggle_completed
        )

        self.delete_button = QPushButton("Delete Task")
        self.delete_button.clicked.connect(self.delete_task)

        right_panel.addWidget(self.new_button)
        right_panel.addWidget(self.save_button)
        right_panel.addWidget(self.complete_button)
        right_panel.addWidget(self.delete_button)

        content_layout.addLayout(left_panel, 3)
        content_layout.addLayout(right_panel, 2)

        main_layout.addLayout(content_layout, 1)

        self.status_label = QLabel("Ready.")
        self.status_label.setObjectName("taskStatus")
        main_layout.addWidget(self.status_label)

        self.complete_button.setEnabled(False)
        self.delete_button.setEnabled(False)

    # ==========================================
    # DATA MANAGEMENT
    # ==========================================

    def load_tasks(self):

        if not self.data_file.exists():
            self.tasks = []
            return

        try:

            with self.data_file.open(
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

            self.tasks = (
                data if isinstance(data, list) else []
            )

            self.tasks = [
                task for task in self.tasks
                if isinstance(task, dict)
            ]

        except (OSError, json.JSONDecodeError):

            self.tasks = []

    def save_tasks_to_file(self):

        temporary_file = self.data_file.with_suffix(".tmp")

        try:

            with temporary_file.open(
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.tasks,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            temporary_file.replace(self.data_file)
            return True

        except OSError as error:

            QMessageBox.warning(
                self,
                "Save Error",
                f"Could not save tasks:\n{error}"
            )

            return False

    # ==========================================
    # DATE HELPERS
    # ==========================================

    def get_task_due_date(self, task):

        try:

            return date.fromisoformat(
                str(task.get("due_date", ""))
            )

        except (ValueError, TypeError):

            return None

    def is_overdue(self, task):

        if task.get("completed", False):
            return False

        due_date = self.get_task_due_date(task)

        return (
            due_date is not None
            and due_date < date.today()
        )

    def is_due_today(self, task):

        if task.get("completed", False):
            return False

        return self.get_task_due_date(task) == date.today()

    def get_task_status_text(self, task):

        if task.get("completed", False):
            return "Completed"

        if self.is_overdue(task):
            return "OVERDUE"

        if self.is_due_today(task):
            return "DUE TODAY"

        return "Pending"

    # ==========================================
    # TASK LIST
    # ==========================================

    def refresh_tasks(self, *args):

        search_text = (
            self.search_input.text().strip().lower()
        )

        selected_filter = self.filter_combo.currentText()
        selected_priority = self.priority_filter.currentText()
        sort_option = self.sort_combo.currentText()

        filtered_tasks = []

        for task in self.tasks:

            title = str(task.get("title", ""))
            description = str(task.get("description", ""))
            completed = task.get("completed", False)
            priority = task.get("priority", "Medium")

            if (
                search_text
                and search_text not in title.lower()
                and search_text not in description.lower()
            ):
                continue

            if selected_filter == "Pending" and completed:
                continue

            if selected_filter == "Completed" and not completed:
                continue

            if selected_filter == "Overdue" and not self.is_overdue(task):
                continue

            if selected_filter == "Due Today" and not self.is_due_today(task):
                continue

            if (
                selected_priority != "All Priorities"
                and priority != selected_priority
            ):
                continue

            filtered_tasks.append(task)

        priority_order = {
            "High": 0,
            "Medium": 1,
            "Low": 2,
        }

        if sort_option == "Due Date":

            filtered_tasks.sort(
                key=lambda task: (
                    task.get("completed", False),
                    task.get("due_date", "9999-12-31")
                )
            )

        elif sort_option == "Newest First":

            filtered_tasks.sort(
                key=lambda task: task.get("created_at", ""),
                reverse=True
            )

        elif sort_option == "Oldest First":

            filtered_tasks.sort(
                key=lambda task: task.get("created_at", "")
            )

        elif sort_option == "Priority":

            filtered_tasks.sort(
                key=lambda task: (
                    task.get("completed", False),
                    priority_order.get(
                        task.get("priority", "Medium"), 1
                    ),
                    task.get("due_date", "9999-12-31")
                )
            )

        elif sort_option == "Title A-Z":

            filtered_tasks.sort(
                key=lambda task: task.get("title", "").lower()
            )

        self.task_list.blockSignals(True)
        self.task_list.clear()

        selected_item = None

        for task in filtered_tasks:

            title = task.get("title", "Untitled")
            priority = task.get("priority", "Medium")
            due_date = task.get("due_date", "No date")
            status = self.get_task_status_text(task)

            item = QListWidgetItem(
                f"{title}\n"
                f"{priority} Priority | Due: {due_date} | {status}"
            )

            item.setData(
                Qt.ItemDataRole.UserRole,
                task.get("id")
            )

            if task.get("completed", False):
                item.setForeground(Qt.GlobalColor.gray)

            elif self.is_overdue(task):
                item.setForeground(Qt.GlobalColor.red)

            elif self.is_due_today(task):
                item.setForeground(Qt.GlobalColor.darkYellow)

            self.task_list.addItem(item)

            if task.get("id") == self.current_task_id:
                selected_item = item

        if selected_item:
            self.task_list.setCurrentItem(selected_item)

        self.task_list.blockSignals(False)

        self.update_statistics()

        if not filtered_tasks:
            self.status_label.setText(
                "No tasks match the current filters."
            )

    # ==========================================
    # STATISTICS
    # ==========================================

    def update_statistics(self):

        total = len(self.tasks)

        completed = sum(
            1 for task in self.tasks
            if task.get("completed", False)
        )

        pending = total - completed

        overdue = sum(
            1 for task in self.tasks
            if self.is_overdue(task)
        )

        progress = (
            round((completed / total) * 100)
            if total else 0
        )

        self.total_label.setText(f"Total: {total}")
        self.pending_label.setText(f"Pending: {pending}")
        self.completed_label.setText(f"Completed: {completed}")
        self.overdue_label.setText(f"Overdue: {overdue}")
        self.progress_label.setText(f"Progress: {progress}%")

    # ==========================================
    # TASK SELECTION
    # ==========================================

    def select_task(self, current, previous):

        if current is None:
            return

        task_id = current.data(Qt.ItemDataRole.UserRole)

        task = next(
            (
                item for item in self.tasks
                if item.get("id") == task_id
            ),
            None
        )

        if task is None:
            return

        self.current_task_id = task_id

        self.task_title_input.setText(
            task.get("title", "")
        )

        self.description_input.setPlainText(
            task.get("description", "")
        )

        priority = task.get("priority", "Medium")

        if priority not in ("Low", "Medium", "High"):
            priority = "Medium"

        self.priority_combo.setCurrentText(priority)

        due_date = task.get("due_date", "")

        parsed_date = QDate.fromString(
            due_date,
            "yyyy-MM-dd"
        )

        if parsed_date.isValid():
            self.due_date_input.setDate(parsed_date)
        else:
            self.due_date_input.setDate(QDate.currentDate())

        if task.get("completed", False):
            self.complete_button.setText("Mark Pending")
        else:
            self.complete_button.setText("Mark Completed")

        self.complete_button.setEnabled(True)
        self.delete_button.setEnabled(True)

        self.status_label.setText(
            f"Selected task: {task.get('title', 'Untitled')}"
        )

    # ==========================================
    # CREATE TASK
    # ==========================================

    def new_task(self):

        self.current_task_id = None

        self.task_list.blockSignals(True)
        self.task_list.clearSelection()
        self.task_list.setCurrentRow(-1)
        self.task_list.blockSignals(False)

        self.task_title_input.clear()
        self.description_input.clear()
        self.priority_combo.setCurrentText("Medium")
        self.due_date_input.setDate(QDate.currentDate())

        self.complete_button.setText("Mark Completed")
        self.complete_button.setEnabled(False)
        self.delete_button.setEnabled(False)

        self.status_label.setText(
            "Creating a new task."
        )

        self.task_title_input.setFocus()

    # ==========================================
    # SAVE TASK
    # ==========================================

    def save_task(self):

        title = self.task_title_input.text().strip()

        if not title:

            QMessageBox.warning(
                self,
                "Missing Title",
                "Please enter a task title."
            )

            return

        description = (
            self.description_input.toPlainText().strip()
        )

        priority = self.priority_combo.currentText()

        due_date = self.due_date_input.date().toString(
            "yyyy-MM-dd"
        )

        existing_task = next(
            (
                task for task in self.tasks
                if task.get("id") == self.current_task_id
            ),
            None
        )

        now = datetime.now().isoformat(timespec="seconds")

        if existing_task:

            existing_task["title"] = title
            existing_task["description"] = description
            existing_task["priority"] = priority
            existing_task["due_date"] = due_date
            existing_task["updated_at"] = now

        else:

            new_task = {
                "id": str(uuid.uuid4()),
                "title": title,
                "description": description,
                "priority": priority,
                "due_date": due_date,
                "completed": False,
                "created_at": now,
                "updated_at": now,
            }

            self.tasks.append(new_task)
            self.current_task_id = new_task["id"]

        if not self.save_tasks_to_file():
            return

        self.complete_button.setEnabled(True)
        self.delete_button.setEnabled(True)

        self.refresh_tasks()
        self.select_saved_task()

        self.status_label.setText(
            "Task saved successfully."
        )

    def select_saved_task(self):

        for index in range(self.task_list.count()):

            item = self.task_list.item(index)

            if item.data(Qt.ItemDataRole.UserRole) == self.current_task_id:

                self.task_list.setCurrentItem(item)
                return

    # ==========================================
    # COMPLETE TASK
    # ==========================================

    def toggle_completed(self):

        if not self.current_task_id:

            QMessageBox.information(
                self,
                "Task Manager",
                "Please select or save a task first."
            )

            return

        task = next(
            (
                item for item in self.tasks
                if item.get("id") == self.current_task_id
            ),
            None
        )

        if task is None:
            return

        task["completed"] = not task.get("completed", False)
        task["updated_at"] = datetime.now().isoformat(
            timespec="seconds"
        )

        if not self.save_tasks_to_file():
            return

        self.refresh_tasks()
        self.select_saved_task()

        self.status_label.setText(
            "Task status updated."
        )

    # ==========================================
    # DELETE TASK
    # ==========================================

    def delete_task(self):

        if not self.current_task_id:

            QMessageBox.information(
                self,
                "Task Manager",
                "Please select a task first."
            )

            return

        answer = QMessageBox.question(
            self,
            "Delete Task",
            "Are you sure you want to delete this task?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        original_tasks = self.tasks

        self.tasks = [
            task for task in self.tasks
            if task.get("id") != self.current_task_id
        ]

        if not self.save_tasks_to_file():

            self.tasks = original_tasks
            return

        self.new_task()
        self.refresh_tasks()

        self.status_label.setText(
            "Task deleted."
        )
