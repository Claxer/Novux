import os
from datetime import datetime

from PySide6.QtWidgets import QMessageBox


def show_file_properties(parent, path):

    if not os.path.exists(path):
        QMessageBox.warning(
            parent,
            "File Properties",
            "The selected item no longer exists."
        )
        return

    try:
        information = os.stat(path)

        name = os.path.basename(path) or path
        item_type = "Folder" if os.path.isdir(path) else "File"

        if os.path.isdir(path):
            size = "Folder"
        else:
            size = f"{information.st_size:,} bytes"

        created = datetime.fromtimestamp(
            information.st_ctime
        ).strftime("%Y-%m-%d %I:%M:%S %p")

        modified = datetime.fromtimestamp(
            information.st_mtime
        ).strftime("%Y-%m-%d %I:%M:%S %p")

        accessed = datetime.fromtimestamp(
            information.st_atime
        ).strftime("%Y-%m-%d %I:%M:%S %p")

        details = (
            f"Name: {name}\n\n"
            f"Type: {item_type}\n\n"
            f"Location: {os.path.dirname(path)}\n\n"
            f"Size: {size}\n\n"
            f"Created: {created}\n\n"
            f"Modified: {modified}\n\n"
            f"Last Accessed: {accessed}"
        )

        QMessageBox.information(
            parent,
            "File Properties",
            details
        )

    except OSError as error:
        QMessageBox.warning(
            parent,
            "File Properties",
            f"Unable to read file properties:\n{error}"
        )
