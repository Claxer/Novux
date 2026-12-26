import json
import uuid

from pathlib import Path

from PySide6.QtCore import QObject, QProcess, Signal


class JavaEngineManager(QObject):

    engine_started = Signal()
    engine_stopped = Signal()
    response_received = Signal(dict)
    error_occurred = Signal(str)
    stderr_received = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.project_root = Path(__file__).resolve().parent.parent

        self.jar_path = (
            self.project_root
            / "java-engine"
            / "target"
            / "novux-java-engine-1.0.0.jar"
        )

        self.process = QProcess(self)
        self.output_buffer = ""

        self.process.started.connect(
            self._handle_started
        )

        self.process.finished.connect(
            self._handle_finished
        )

        self.process.readyReadStandardOutput.connect(
            self._read_standard_output
        )

        self.process.readyReadStandardError.connect(
            self._read_standard_error
        )

        self.process.errorOccurred.connect(
            self._handle_process_error
        )

    def start(self):

        if self.process.state() != QProcess.ProcessState.NotRunning:
            return

        if not self.jar_path.exists():
            self.error_occurred.emit(
                f"Java engine JAR not found: {self.jar_path}"
            )
            return

        self.output_buffer = ""

        self.process.setWorkingDirectory(
            str(self.jar_path.parent)
        )

        self.process.start(
            "java",
            [
                "-jar",
                str(self.jar_path)
            ]
        )

    def is_running(self):

        return (
            self.process.state()
            == QProcess.ProcessState.Running
        )

    def send_request(self, action, request_id=None, **parameters):

        if not self.is_running():
            self.error_occurred.emit(
                "Cannot send a request because the Java engine is not running."
            )
            return None

        if not isinstance(action, str) or not action.strip():
            self.error_occurred.emit(
                "A valid command action is required."
            )
            return None

        request_id = request_id or str(uuid.uuid4())

        request = {
            "request_id": request_id,
            "action": action.strip()
        }

        request.update(parameters)

        try:
            message = json.dumps(
                request,
                ensure_ascii=False
            ) + "\n"

            written = self.process.write(
                message.encode("utf-8")
            )

            if written < 0:
                self.error_occurred.emit(
                    "Failed to write a request to the Java engine."
                )
                return None

            return request_id

        except (TypeError, ValueError) as exception:
            self.error_occurred.emit(
                f"Could not encode Java engine request: {exception}"
            )
            return None

    def stop(self):

        if self.process.state() == QProcess.ProcessState.NotRunning:
            return

        # Closing the input channel sends EOF to the Java engine.
        self.process.closeWriteChannel()

    def _handle_started(self):

        self.engine_started.emit()

    def _handle_finished(self, exit_code, exit_status):

        self.output_buffer = ""
        self.engine_stopped.emit()

    def _read_standard_output(self):

        data = bytes(
            self.process.readAllStandardOutput()
        ).decode("utf-8", errors="replace")

        self.output_buffer += data

        while "\n" in self.output_buffer:

            line, self.output_buffer = (
                self.output_buffer.split("\n", 1)
            )

            line = line.strip()

            if not line:
                continue

            self._process_response_line(line)

    def _process_response_line(self, line):

        try:
            response = json.loads(line)

            if not isinstance(response, dict):
                raise ValueError(
                    "The Java engine returned a non-object JSON response."
                )

            self.response_received.emit(response)

        except (json.JSONDecodeError, ValueError) as exception:
            self.error_occurred.emit(
                f"Invalid response from Java engine: {exception}"
            )

    def _read_standard_error(self):

        data = bytes(
            self.process.readAllStandardError()
        ).decode("utf-8", errors="replace")

        if data.strip():
            self.stderr_received.emit(data.strip())

    def _handle_process_error(self, error):

        if error == QProcess.ProcessError.FailedToStart:
            message = (
                "Could not start the Java engine. "
                "Check that Java is installed and available in PATH."
            )
        else:
            message = self.process.errorString()

        self.error_occurred.emit(message)
