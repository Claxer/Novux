from pathlib import Path

from PySide6.QtGui import QColor
from PySide6.QtWidgets import QApplication


class AppearanceManager:

    ACCENT_COLORS = {
        "Cyan": "#48DDF5",
        "Blue": "#3B82F6",
        "Purple": "#A78BFA",
        "Green": "#65E6B4",
    }

    WALLPAPERS = {
        "dark": {
            "default": "#0B1020",
            "midnight": "#080D1A",
            "deep_space": "#111B33",
        },
        "light": {
            "default": "#F2F5FA",
            "midnight": "#E7ECF5",
            "deep_space": "#DCE7F5",
        },
    }

    LIGHT_PALETTE = {
        "#080B14": "#F4F7FC",
        "#131B2F": "#FFFFFF",
        "#111A2C": "#FFFFFF",
        "#0F1728": "#F3F6FB",
        "#17243B": "#E9EEF6",
        "#162239": "#F1F4F9",
        "#263D60": "#DDE6F1",
        "#263650": "#DDE5EF",
        "#304362": "#CBD5E1",
        "#253450": "#CBD5E1",
        "#1D2A43": "#CBD5E1",
        "#293B58": "#CBD5E1",
        "#10172A": "#E8EDF5",
        "#080E1B": "#F8FAFC",
        "#A3B2CE": "#64748B",
        "#8B9AB8": "#64748B",
        "#DCE8FF": "#263449",
        "#D5DFF2": "#34445B",
        "#E8EEFF": "#1F2937",
    }

    def __init__(self, settings_manager):

        self.settings_manager = settings_manager

        self.project_directory = (
            Path(__file__).resolve().parent.parent
        )

        self.stylesheet_path = (
            self.project_directory
            / "resources"
            / "styles.qss"
        )

        self.additional_stylesheet_path = (
            self.project_directory
            / "resources"
            / "settings_styles.qss"
        )

    @staticmethod
    def _shade(hex_color, factor):

        color = QColor(hex_color)

        if factor >= 1:
            return color.lighter(
                int(factor * 100)
            ).name().upper()

        return color.darker(
            int(100 / factor)
        ).name().upper()

    def _read_stylesheets(self):

        if not self.stylesheet_path.exists():
            raise FileNotFoundError(
                f"Novux stylesheet was not found: "
                f"{self.stylesheet_path}"
            )

        stylesheet = self.stylesheet_path.read_text(
            encoding="utf-8"
        )

        if self.additional_stylesheet_path.exists():

            stylesheet += "\n\n" + (
                self.additional_stylesheet_path.read_text(
                    encoding="utf-8"
                )
            )

        return stylesheet

    def apply(self, desktop, workspace):

        app = QApplication.instance()

        if app is None:
            return

        theme = str(
            self.settings_manager.get_setting(
                "appearance",
                "theme",
                "dark"
            )
        ).lower()

        if theme not in ("dark", "light"):
            theme = "dark"

        accent = self.settings_manager.get_setting(
            "appearance",
            "accent_color",
            "#48DDF5"
        )

        if accent not in self.ACCENT_COLORS.values():
            accent = "#48DDF5"

        wallpaper = str(
            self.settings_manager.get_setting(
                "appearance",
                "wallpaper",
                "default"
            )
        ).lower()

        wallpaper_color = self.WALLPAPERS[theme].get(
            wallpaper,
            self.WALLPAPERS[theme]["default"]
        )

        stylesheet = self._read_stylesheets()

        # Apply the light theme palette.
        if theme == "light":

            for original, replacement in self.LIGHT_PALETTE.items():

                stylesheet = stylesheet.replace(
                    original,
                    replacement
                )

        # Generate colors based on the selected accent.
        accent_dark = self._shade(accent, 0.62)
        accent_hover = self._shade(accent, 0.82)
        accent_selection = self._shade(accent, 0.48)

        # Apply accent color throughout the interface.
        stylesheet = stylesheet.replace(
            "#48DDF5",
            accent
        )

        stylesheet = stylesheet.replace(
            "#173A55",
            accent_dark
        )

        stylesheet = stylesheet.replace(
            "#245C79",
            accent_hover
        )

        stylesheet = stylesheet.replace(
            "#17465C",
            accent_selection
        )

        # Apply selected wallpaper color.
        stylesheet = stylesheet.replace(
            "#0B1020",
            wallpaper_color
        )

        app.setStyleSheet(stylesheet)

        # Update the workspace background.
        workspace.setBackground(
            QColor(wallpaper_color)
        )

        workspace.setStyleSheet(
            f"""
            QMdiArea#workspace {{
                background-color: {wallpaper_color};
            }}
            """
        )

        # Update the main desktop background.
        if theme == "dark":

            desktop.setStyleSheet(
                """
                QWidget#novuxDesktop {
                    background-color: #080B14;
                }
                """
            )

        else:

            desktop.setStyleSheet(
                """
                QWidget#novuxDesktop {
                    background-color: #F4F7FC;
                }
                """
            )
