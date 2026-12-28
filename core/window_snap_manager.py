from PySide6.QtCore import QRect, QSize


class WindowSnapManager:
    def __init__(self, workspace):
        self.workspace = workspace
        self.original_sizes = {}

    def get_workspace_rect(self):
        return self.workspace.viewport().rect()

    def get_snap_rect(self, position):
        rect = self.get_workspace_rect()

        half_width = rect.width() // 2
        half_height = rect.height() // 2

        positions = {
            "left": QRect(0, 0, half_width, rect.height()),
            "right": QRect(
                half_width, 0,
                rect.width() - half_width,
                rect.height()
            ),
            "top_left": QRect(0, 0, half_width, half_height),
            "top_right": QRect(
                half_width, 0,
                rect.width() - half_width,
                half_height
            ),
            "bottom_left": QRect(
                0, half_height,
                half_width,
                rect.height() - half_height
            ),
            "bottom_right": QRect(
                half_width, half_height,
                rect.width() - half_width,
                rect.height() - half_height
            ),
            "maximize": rect
        }

        return positions.get(position)

    def snap_window(self, window, position):
        if window is None:
            return False

        target_rect = self.get_snap_rect(position)

        if target_rect is None:
            return False

        if window not in self.original_sizes:
            self.original_sizes[window] = {
                "minimum": window.minimumSize(),
                "maximum": window.maximumSize(),
                "geometry": window.geometry()
            }

        original = self.original_sizes[window]

        window.setMinimumSize(QSize(1, 1))
        window.setMaximumSize(QSize(16777215, 16777215))
        window.setGeometry(target_rect)

        return True

    def restore_window(self, window):
        if window is None or window not in self.original_sizes:
            return False

        original = self.original_sizes.pop(window)

        window.setMinimumSize(original["minimum"])
        window.setMaximumSize(original["maximum"])
        window.setGeometry(original["geometry"])

        return True

    def forget_window(self, window):
        self.original_sizes.pop(window, None)
