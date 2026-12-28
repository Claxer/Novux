# Novux — Futuristic Desktop Environment

Novux is a Python-based desktop environment designed to simulate a modern operating system experience. It features a customizable desktop interface, application windows, system utilities, productivity tools, and system monitoring.

Built with **Python 3.14, PySide6, and Java 25**, Novux follows a hybrid architecture: Python powers the desktop interface and applications, while Java provides a separate backend engine for system services and future functionality.

Novux is currently under active development.

## Features

Novux brings several desktop applications and utilities together in one environment.

### Desktop Experience
- Modern desktop interface with a dark theme and customizable accent colors.
- Application dock, desktop shortcuts, and top panel.
- Multiple application windows with movement, resizing, and window reuse.
- Window Snap Manager for arranging application windows into left, right, and four-corner layouts.
- Keyboard shortcuts for window snapping, maximizing, and restoring.
- Application Launcher with search, categories, favorites, and recently opened applications.
- Quick Settings for desktop preferences and system information.
- Universal Search with the `Ctrl + Space` keyboard shortcut.
- Application-level power menu and desktop widgets.

### System Monitoring and Management
- System Monitor for CPU, memory, disk, and network usage.
- Process Manager for viewing, searching, and managing running processes.
- System Information for hardware, operating system, and runtime details.
- Performance History for viewing recent resource usage.
- System Resource Alerts for configurable usage warnings.
- System Diagnostics for selected system health checks.
- Storage Analyzer for inspecting drives, folders, and large files.
- Startup Manager for inspecting Windows startup entries.
- Network Manager and Network Monitor for network information and traffic.

### File and System Utilities
- File Manager with file operations, search, properties, and folder bookmarks.
- Built-in Terminal for executing supported Windows commands.
- System Cleanup for reviewing temporary files.
- Backup Manager for creating local ZIP backups.
- Backup History for inspecting and managing backup archives.
- Security Center for selected Windows security information.

### Productivity
- Notes for creating and managing text notes.
- Clipboard Manager for maintaining a local text clipboard history.
- Task Manager for organizing tasks, priorities, and due dates.
- Calendar and Scheduler for managing locally stored events.
- Notification Center for reviewing notifications.
- System Activity Center for viewing recorded application and notification activity.

### Hybrid Java Backend
- Separate Java 25 backend engine managed by the Python desktop.
- Maven-based Java project and executable JAR packaging.
- JSON Lines communication between Python and Java.
- Backend commands for ping, health checks, version information, and system information.
- Java engine status indicator and periodic health monitoring.

**Important:** Novux is a desktop environment simulator, not a replacement for Windows or a standalone operating system. Some features interact with Windows, while others simulate desktop-level behavior within Novux. Certain modules are still under development and require additional testing.

## Requirements

Before installing Novux, make sure you have:

- Windows 10 or Windows 11 (recommended).
- Python 3.14.
- Java 25 or a compatible Java runtime.
- Apache Maven.
- Git.

Some system utilities depend on Windows-specific functionality, including PowerShell, Windows Security, and the Windows Registry.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Claxer/Novux.git
```

### 2. Open the Project Directory

```bash
cd Novux
```

### 3. Create a Python Virtual Environment

```powershell
py -3.14 -m venv .venv
```

### 4. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 6. Verify Java and Maven

Check that Java and Maven are available:

```powershell
java -version
mvn -version
```

### 7. Build the Java Backend

From the project root:

```powershell
cd .\java-engine
mvn clean package
```

After a successful build, return to the project root:

```powershell
cd ..
```

The Java engine JAR should be generated inside:

```text
java-engine/target/
```

## Running Novux

Make sure your virtual environment is activated and the Java backend has been built.

From the project root, run:

```powershell
python main.py
```

The Novux desktop will launch and manage its Java backend process.

## Project Status

<ins>Active Development</ins>

Novux is actively being developed. Its current implementation includes a desktop environment, multiple built-in applications, system utilities, productivity tools, and an integrated Java backend.

The Java engine has passed its Python–Java communication tests, including its initial health, version, and system information commands. The desktop integration and engine health indicator have also been verified.

Not every application has completed runtime testing. Some features remain limited, simulated, or under development. Additional testing, integration, performance improvements, and interface refinement are ongoing.

## License

No license has been specified for this repository yet. Check this section for licensing information once a license has been selected.