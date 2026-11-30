import json
from pathlib import Path


class SettingsManager:

    DEFAULT_SETTINGS = {
        "appearance": {
            "theme": "dark",
            "accent_color": "#48DDF5",
            "wallpaper": "default"
        },

        "desktop": {
            "show_desktop_icons": True,
            "show_clock": True,
            "show_system_status": True
        },

        "system": {
            "notifications_enabled": True,
            "confirm_before_closing": True,
            "startup_app": "dashboard"
        }
    }

    def __init__(self):
        self.project_directory = Path(__file__).resolve().parent.parent

        self.data_directory = self.project_directory / "data"
        self.settings_file = self.data_directory / "settings.json"

        self.settings = self.load_settings()

    def load_settings(self):
        """
        Load saved settings from the JSON file.
        If the file does not exist or contains invalid data,
        use the default settings.
        """

        self.data_directory.mkdir(parents=True, exist_ok=True)

        if not self.settings_file.exists():
            self.save_settings(self.DEFAULT_SETTINGS)
            return self.copy_defaults()

        try:
            with open(self.settings_file, "r", encoding="utf-8") as file:
                saved_settings = json.load(file)

            if not isinstance(saved_settings, dict):
                raise ValueError("Invalid settings format.")

            settings = self.copy_defaults()
            self.merge_settings(settings, saved_settings)

            return settings

        except (json.JSONDecodeError, OSError, ValueError):
            settings = self.copy_defaults()
            self.save_settings(settings)
            return settings

    def copy_defaults(self):
        """
        Return a separate copy of the default settings.
        """

        return json.loads(json.dumps(self.DEFAULT_SETTINGS))

    def merge_settings(self, default_settings, saved_settings):
        """
        Preserve default values when new settings are added
        in future versions of Novux.
        """

        for key, value in saved_settings.items():

            if key not in default_settings:
                continue

            if isinstance(default_settings[key], dict) and isinstance(value, dict):
                self.merge_settings(default_settings[key], value)

            elif not isinstance(default_settings[key], dict):
                default_settings[key] = value

    def save_settings(self, settings=None):
        """
        Save settings to the JSON configuration file.
        """

        if settings is None:
            settings = self.settings

        self.data_directory.mkdir(parents=True, exist_ok=True)

        with open(self.settings_file, "w", encoding="utf-8") as file:
            json.dump(settings, file, indent=4)

    def get_setting(self, section, key, default=None):
        """
        Retrieve an individual setting.
        """

        return self.settings.get(section, {}).get(key, default)

    def set_setting(self, section, key, value):
        """
        Update and save an individual setting.
        """

        if section not in self.settings:
            self.settings[section] = {}

        self.settings[section][key] = value

        self.save_settings()

    def get_all_settings(self):
        """
        Return all current settings.
        """

        return self.settings

    def reset_settings(self):
        """
        Restore all settings to their original defaults.
        """

        self.settings = self.copy_defaults()
        self.save_settings()

        return self.settings
