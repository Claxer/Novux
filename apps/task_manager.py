import json
import uuid

from datetime import date, datetime
from pathlib import Path

from PySide6.QtCore import Qt, QDate
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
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

        # Task statistics

        stats_layout = QHBoxLayout()

        self.total_label = QLabel("Total: 0")
        self.pending_label = QLabel("Pending: 0")
        self.completed_label = QLabel("Completed: 0")

        self.total_label.setObjectName("taskStat")
        self.pending_label.setObjectName("taskStat")
        self.completed_label.setObjectName("taskStat")

        stats_layout.addWidget(self.total_label)
        stats_layout.addWidget(self.pending_label)
        stats_layout.addWidget(self.completed_label)
        stats_layout.addStretch()

        main_layout.addLayout(stats_layout)

        # Main content

        content_layout = QHBoxLayout()
        content_layout.setSpacing(16)

        # Left side: Task list

        left_panel = QVBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search tasks...")
        self.search_input.textChanged.connect(
            self.refresh_tasks
        )

        self.filter_combo = QComboBox()
        self.filter_combo.addItems([
            "All Tasks",
            "Pending",
            "Completed"
        ])

        self.filter_combo.currentTextChanged.connect(
            self.refresh_tasks
        )

        left_panel.addWidget(self.search_input)
        left_panel.addWidget(self.filter_combo)

        self.task_list = QListWidget()
        self.task_list.setObjectName("taskList")

        self.task_list.currentItemChanged.connect(
            self.select_task
        )

        left_panel.addWidget(self.task_list)

        # Right side: Task editor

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
            "High"
        ])

        self.due_date_input = QDateEdit()
        self.due_date_input.setCalendarPopup(True)
        self.due_date_input.setDisplayFormat("yyyy-MM-dd")
        self.due_date_input.setDate(QDate.currentDate())

        right_panel.addWidget(
            QLabel("Title")
        )
        right_panel.addWidget(
            self.task_title_input
        )

        right_panel.addWidget(
            QLabel("Description")
        )
        right_panel.addWidget(
            self.description_input
        )

        right_panel.addWidget(
            QLabel("Priority")
        )
        right_panel.addWidget(
            self.priority_combo
        )

        right_panel.addWidget(
            QLabel("Due Date")
        )
        right_panel.addWidget(
            self.due_date_input
        )

        right_panel.addStretch()

        self.new_button = QPushButton("New Task")
        self.new_button.clicked.connect(
            self.new_task
        )

        self.save_button = QPushButton("Save Task")
        self.save_button.clicked.connect(
            self.save_task
        )

        self.complete_button = QPushButton("Mark Completed")
        self.complete_button.clicked.connect(
            self.toggle_completed
        )

        self.delete_button = QPushButton("Delete Task")
        self.delete_button.clicked.connect(
            self.delete_task
        )

        right_panel.addWidget(self.new_button)
        right_panel.addWidget(self.save_button)
        right_panel.addWidget(self.complete_button)
        right_panel.addWidget(self.delete_button)

        content_layout.addLayout(left_panel, 3)
        content_layout.addLayout(right_panel, 2)

        main_layout.addLayout(content_layout, 1)

        self.status_label = QLabel(
            "Ready."
        )
        self.status_label.setObjectName("taskStatus")

        main_layout.addWidget(self.status_label)

    # -------------------------
    # DATA MANAGEMENT
    # -------------------------

    def load_tasks(self):

        if not self.data_file.exists():
            return

        try:
            with open(
                self.data_file,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

                if isinstance(data, list):
                    self.tasks = data

        except (OSError, json.JSONDecodeError):
            self.tasks = []

    def save_tasks_to_file(self):

        temporary_file = self.data_file.with_suffix(".tmp")

        try:
            with open(
                temporary_file,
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

    # -------------------------
    # TASK LIST
    # -------------------------

    def refresh_tasks(self):

        search_text = self.search_input.text().lower()
        selected_filter = self.filter_combo.currentText()

        self.task_list.blockSignals(True)
        self.task_list.clear()

        filtered_tasks = []

        for task in self.tasks:

            title = task.get("title", "")
            description = task.get("description", "")
            completed = task.get("completed", False)

            if search_text not in title.lower() and search_text not in description.lower():
                continue

            if selected_filter == "Pending" and completed:
                continue

            if selected_filter == "Completed" and not completed:
                continue

            filtered_tasks.append(task)

        filtered_tasks.sort(
            key=lambda task: (
                task.get("completed", False),
                task.get("due_date", "9999-12-31")
            )
        )

        for task in filtered_tasks:

            title = task.get("title", "Untitled")
            priority = task.get("priority", "Medium")
            due_date = task.get("due_date", "No date")
            completed = task.get("completed", False)

            status = "Completed" if completed else "Pending"

            item = QListWidgetItem(
                f"{title}\n"
                f"{priority} Priority | Due: {due_date} | {status}"
            )

            item.setData(
                Qt.UserRole,
                task.get("id")
            )

            if completed:
                item.setForeground(Qt.gray)

            self.task_list.addItem(item)

        self.task_list.blockSignals(False)

        self.update_statistics()

    def update_statistics(self):

        total = len(self.tasks)

        completed = sum(
            1 for task in self.tasks
            if task.get("completed", False)
        )

        pending = total - completed

        self.total_label.setText(
            f"Total: {total}"
        )

        self.pending_label.setText(
            f"Pending: {pending}"
        )

        self.completed_label.setText(
            f"Completed: {completed}"
        )

    # -------------------------
    # TASK SELECTION
    # -------------------------

    def select_task(self, current, previous):

        if current is None:
            return

        task_id = current.data(Qt.UserRole)

        for task in self.tasks:

            if task.get("id") == task_id:

                self.current_task_id = task_id

                self.task_title_input.setText(
                    task.get("title", "")
                )

                self.description_input.setPlainText(
                    task.get("description", "")
                )

                self.priority_combo.setCurrentText(
                    task.get("priority", "Medium")
                )

                due_date = task.get("due_date", "")

                parsed_date = QDate.fromString(
                    due_date,
                    "yyyy-MM-dd"
                )

                if parsed_date.isValid():
                    self.due_date_input.setDate(parsed_date)
                else:
                    self.due_date_input.setDate(
                        QDate.currentDate()
                    )

                if task.get("completed", False):
                    self.complete_button.setText(
                        "Mark Pending"
                    )
                else:
                    self.complete_button.setText(
                        "Mark Completed"
                    )

                return

    # -------------------------
    # CREATE TASK
    # -------------------------

    def new_task(self):

        self.current_task_id = None

        self.task_list.blockSignals(True)
        self.task_list.clearSelection()
        self.task_list.setCurrentRow(-1)
        self.task_list.blockSignals(False)

        self.task_title_input.clear()
        self.description_input.clear()

        self.priority_combo.setCurrentText("Medium")

        self.due_date_input.setDate(
            QDate.currentDate()
        )

        self.complete_button.setText(
            "Mark Completed"
        )

        self.status_label.setText(
            "Creating a new task."
        )

        self.task_title_input.setFocus()

    # -------------------------
    # SAVE TASK
    # -------------------------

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

        existing_task = None

        if self.current_task_id:

            for task in self.tasks:

                if task.get("id") == self.current_task_id:
                    existing_task = task
                    break

        if existing_task:

            existing_task["title"] = title
            existing_task["description"] = description
            existing_task["priority"] = priority
            existing_task["due_date"] = due_date
            existing_task["updated_at"] = datetime.now().isoformat(
                timespec="seconds"
            )

        else:

            new_task = {
                "id": str(uuid.uuid4()),
                "title": title,
                "description": description,
                "priority": priority,
                "due_date": due_date,
                "completed": False,
                "created_at": datetime.now().isoformat(
                    timespec="seconds"
                ),
                "updated_at": datetime.now().isoformat(
                    timespec="seconds"
                )
            }

            self.tasks.append(new_task)
            self.current_task_id = new_task["id"]

        if not self.save_tasks_to_file():
            return

        self.refresh_tasks()
        self.select_saved_task()

        self.status_label.setText(
            "Task saved successfully."
        )

    def select_saved_task(self):

        for index in range(self.task_list.count()):

            item = self.task_list.item(index)

            if item.data(Qt.UserRole) == self.current_task_id:

                self.task_list.setCurrentItem(item)
                return

    # -------------------------
    # COMPLETE TASK
    # -------------------------

    def toggle_completed(self):

        if not self.current_task_id:

            QMessageBox.information(
                self,
                "Task Manager",
                "Please select or save a task first."
            )

            return

        for task in self.tasks:

            if task.get("id") == self.current_task_id:

                task["completed"] = not task.get(
                    "completed",
                    False
                )

                task["updated_at"] = datetime.now().isoformat(
                    timespec="seconds"
                )

                break

        if not self.save_tasks_to_file():
            return

        self.refresh_tasks()
        self.select_saved_task()

        self.status_label.setText(
            "Task status updated."
        )

    # -------------------------
    # DELETE TASK
    # -------------------------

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
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if answer != QMessageBox.Yes:
            return

        self.tasks = [
            task for task in self.tasks
            if task.get("id") != self.current_task_id
        ]

        if not self.save_tasks_to_file():
            return

        self.new_task()
        self.refresh_tasks()

        self.status_label.setText(
            "Task deleted."
        )
