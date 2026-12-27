import sys
import json

from PySide6.QtCore import QCoreApplication, QTimer

from core.java_engine_manager import JavaEngineManager


app = QCoreApplication(sys.argv)

engine = JavaEngineManager()

received_responses = []

expected_responses = 4


def send_test_requests():
    print("\nJava engine started successfully.")
    print("Sending test requests...\n")

    engine.send_request("ping", request_id="001")
    engine.send_request("health_check", request_id="002")
    engine.send_request("version", request_id="003")
    engine.send_request("system_info", request_id="004")


def handle_response(response):
    received_responses.append(response)

    print("Java response:")
    print(
        json.dumps(
            response,
            indent=4
        )
    )
    print("-" * 50)

    if len(received_responses) >= expected_responses:
        print("\nAll four test requests were received.")
        engine.stop()


def handle_error(message):
    print("\nJava engine error:")
    print(message)


def handle_stopped():
    print("\nJava engine stopped.")

    if len(received_responses) == expected_responses:
        print("PYTHON-JAVA CONNECTION TEST: PASSED")
    else:
        print("PYTHON-JAVA CONNECTION TEST: FAILED")

    app.quit()


def handle_stderr(message):
    print("[JAVA]", message)


engine.engine_started.connect(send_test_requests)
engine.response_received.connect(handle_response)
engine.error_occurred.connect(handle_error)
engine.engine_stopped.connect(handle_stopped)
engine.stderr_received.connect(handle_stderr)

timeout = QTimer()
timeout.setSingleShot(True)


def handle_timeout():
    print("\nTest timed out.")

    if engine.is_running():
        engine.stop()

    app.quit()


timeout.timeout.connect(handle_timeout)
timeout.start(15000)

print("Starting Novux Java Engine...")

engine.start()

sys.exit(app.exec())
