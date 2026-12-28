import json
import platform
import subprocess


class HardwareInformation:
    def __init__(self):
        self.is_windows = platform.system() == "Windows"

    def _run_powershell(self, command):
        if not self.is_windows:
            return None

        powershell = "powershell.exe"

        try:
            result = subprocess.run(
                [
                    powershell,
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    command
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=10,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
            )

            if result.returncode != 0 or not result.stdout.strip():
                return None

            return json.loads(result.stdout)

        except (
            subprocess.TimeoutExpired,
            subprocess.SubprocessError,
            json.JSONDecodeError,
            OSError
        ):
            return None

    def get_cpu_information(self):
        command = """
        Get-CimInstance Win32_Processor |
        Select-Object Name, Manufacturer, NumberOfCores,
        NumberOfLogicalProcessors, MaxClockSpeed, CurrentClockSpeed |
        ConvertTo-Json -Compress
        """

        result = self._run_powershell(command)

        if not result:
            return {
                "available": False,
                "name": platform.processor() or "Unknown",
                "manufacturer": "Unknown",
                "physical_cores": "Unknown",
                "logical_processors": "Unknown",
                "max_clock_mhz": None,
                "current_clock_mhz": None
            }

        if isinstance(result, list):
            result = result[0] if result else {}

        return {
            "available": True,
            "name": result.get("Name", "Unknown"),
            "manufacturer": result.get("Manufacturer", "Unknown"),
            "physical_cores": result.get("NumberOfCores", "Unknown"),
            "logical_processors": result.get(
                "NumberOfLogicalProcessors", "Unknown"
            ),
            "max_clock_mhz": result.get("MaxClockSpeed"),
            "current_clock_mhz": result.get("CurrentClockSpeed")
        }

    def get_gpu_information(self):
        command = """
        @(Get-CimInstance Win32_VideoController |
        Select-Object Name, DriverVersion, AdapterCompatibility,
        VideoProcessor, PNPDeviceID) |
        ConvertTo-Json -Compress
        """

        result = self._run_powershell(command)

        if not result:
            return []

        if isinstance(result, dict):
            result = [result]

        graphics_cards = []

        for gpu in result:
            name = gpu.get("Name", "Unknown")

            graphics_cards.append({
                "name": name,
                "driver_version": gpu.get("DriverVersion", "Unknown"),
                "manufacturer": gpu.get(
                    "AdapterCompatibility", "Unknown"
                ),
                "video_processor": gpu.get(
                    "VideoProcessor", "Unknown"
                ),
                "device_id": gpu.get("PNPDeviceID", "Unknown")
            })

        return graphics_cards
