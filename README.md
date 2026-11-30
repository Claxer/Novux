# Novux — Futuristic Desktop Environment

Novux is a Python-based desktop environment designed to simulate a modern, futuristic operating system experience. Built using **Python 3.14 and PySide6**, the project focuses on creating an interactive desktop interface with application windows, system monitoring, process management, file browsing, terminal access, system settings, and a clean, dark-themed design.

The project is currently under active development, with its desktop interface, application window management, System Monitor, Process Manager, expanded File Manager, Terminal, and initial System Settings implementation.

## Implemented Features

### Desktop Environment
- **Desktop Interface** — A full-screen desktop environment with a futuristic design.
- **Top Panel** — Displays system information and a live clock.
- **Desktop Shortcuts** — Provides quick access to available applications.
- **Application Dock** — A dock for launching applications.
- **Dark Theme** — A modern dark interface with cyan and blue accents.

### Window Management
- **Multiple Application Windows** — Open and manage multiple application windows.
- **Window Movement** — Drag windows around the desktop.
- **Window Resizing** — Adjust application window dimensions.
- **Minimize and Maximize** — Control application window states.
- **Window Closing** — Close individual application windows.
- **Window Reuse** — Selecting an already-open application activates its existing window.

### System Monitor
- **CPU Usage** — Displays real-time processor usage.
- **RAM Usage** — Displays memory utilization.
- **Disk Usage** — Displays system drive utilization.
- **Hardware Information** — Shows processor details, core counts, total RAM, and system drive capacity.
- **Automatic Updates** — Refreshes system statistics every second.

### Process Manager
- **Running Process List** — Displays currently running system processes.
- **Process Information** — Shows process IDs (PID), names, CPU usage, and memory consumption.
- **Process Search** — Search for processes using their names or PIDs.
- **Manual Refresh** — Refresh the process list when needed.
- **Automatic Refresh** — Updates the process list periodically.
- **End Process** — Allows users to terminate selected processes with a confirmation prompt.
- **Process Protection** — Includes basic safeguards for selected protected processes.

### File Manager
- **File and Folder Browser** — Displays files and folders from the local file system.
- **Directory Navigation** — Browse through folders and directories.
- **Back and Forward Navigation** — Move between previously visited locations.
- **Parent Directory Navigation** — Navigate to the parent folder.
- **Path Input** — Enter a directory path to navigate directly to a location.
- **File Opening** — Open files using their default Windows applications.
- **Manual Refresh** — Refresh the displayed file and folder list.
- **File System View** — Uses a tree-based interface to organize and display files and folders.
- **Create New Folder** — Create folders directly from the File Manager.
- **Create New File** — Create new files in the current directory.
- **Rename Items** — Rename existing files and folders.
- **Copy and Cut** — Copy or cut files and folders for file management operations.
- **Paste Items** — Paste copied or cut items into another directory.
- **Delete Items** — Delete selected files and folders.
- **File Properties** — View information about files and folders, including file size and modification details.
- **Context Menu** — Access file management actions through a right-click menu.
- **File Search** — Search for files and folders by name within a selected directory tree.
- **Modular File Management** — Separates file operations, file properties, context menus, and search functionality into dedicated Python modules.

### Terminal
- **Terminal Interface** — Provides a built-in command-line interface within the Novux desktop environment.
- **Command Execution** — Executes supported commands through the Windows Command Prompt.
- **Built-in Commands** — Includes `help`, `clear`, `cls`, `pwd`, `dir`, `ls`, and `cd`.
- **Directory Navigation** — Navigate between directories using relative or absolute paths.
- **Working Directory** — Displays the current terminal directory.
- **Command Output** — Displays command results and output inside the terminal window.
- **Command Input** — Accepts commands through a dedicated input field and Run button.
- **Execution Timeout** — Applies a time limit to external command execution.

### System Settings
- **Settings Interface** — Provides a dedicated settings application within the Novux desktop environment.
- **Settings Navigation** — Organizes configuration options into General, Appearance, Desktop, Notifications, and System sections.
- **General Settings** — Provides startup application preferences.
- **Appearance Settings** — Includes options for dark and light themes, accent colors, and wallpaper preferences.
- **Desktop Settings** — Allows users to configure the visibility of desktop shortcuts, the clock, and system status indicators.
- **Notification Settings** — Provides an option to enable or disable notifications.
- **System Settings** — Includes a preference for confirming before closing applications.
- **Automatic Settings Storage** — Saves configuration changes to a local JSON settings file.
- **Settings Reset** — Allows users to restore the default settings.
- **Shared Settings Manager** — Uses a centralized settings manager to load, update, save, and reset configuration values.
- **Desktop Integration** — Connects desktop visibility preferences to the main desktop interface.

*Note: The settings interface and configuration storage have been implemented. Some preferences, including theme changes, accent colors, wallpaper selection, notifications, startup behavior, and close confirmations, still require further integration with the desktop environment.*

## Technologies Used

- **Python 3.14** — Main programming language.
- **PySide6** — Desktop application framework.
- **Qt Style Sheets (QSS)** — Interface styling and customization.
- **psutil** — System monitoring and process management.
- **JSON** — Local settings storage and configuration.
- **Visual Studio Code** — Development environment.

## Project Structure

```text
Novux/
├── main.py
├── apps/
│   ├── __init__.py
│   ├── system_monitor.py
│   ├── process_manager.py
│   ├── file_manager.py
│   ├── terminal.py
│   ├── settings_manager.py
│   ├── settings_panel.py
│   └── file_manager_tools/
│       ├── __init__.py
│       ├── file_operations.py
│       ├── file_properties.py
│       ├── file_context_menu.py
│       └── file_search.py
├── desktop/
│   ├── __init__.py
│   └── desktop.py
├── resources/
│   └── styles.qss
├── data/
│   └── settings.json
├── requirements.txt
└── README.md
```

*The `data/` directory and `settings.json` file are generated automatically when the Settings Manager initializes and saves the default configuration.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Claxer/Novux.git
```

### 2. Navigate to the Project Directory

```bash
cd Novux
```

### 3. Create a Virtual Environment

```bash
py -3.14 -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Novux

```bash
python main.py
```

## Development Progress

| Component | Status |
|---|---|
| Project Setup | Completed |
| Virtual Environment | Completed |
| PySide6 Configuration | Completed |
| Desktop Interface | Completed |
| Dark Theme and Styling | Completed |
| Top Panel and Live Clock | Completed |
| Desktop Shortcuts | Completed |
| Application Dock | Completed |
| Window Management | Completed |
| System Monitor | Implemented and Tested |
| Process Manager | Implemented |
| File Manager | Expanded Implementation |
| File Operations | Implemented |
| File Properties | Implemented |
| File Context Menu | Implemented |
| File Search | Implemented |
| Terminal | Implemented |
| Settings Manager | Implemented |
| Settings Panel | Implemented |
| JSON Settings Storage | Implemented |
| Desktop Settings Integration | Implemented in Code |
| Appearance Customization | Initial Implementation |
| Full Settings Integration | In Progress |

## Project Status

Novux is currently in active development. The project has progressed from a basic desktop interface into a desktop environment simulator with multiple built-in applications and system utilities.

The current implementation includes desktop window management, system monitoring, process management, an expanded File Manager, a built-in Terminal, and an initial System Settings application.

The expanded File Manager introduces additional file management functionality, including creating, renaming, copying, moving, deleting, searching, and viewing properties of files and folders. Its functionality is organized into separate modules to improve project structure and maintainability.

The built-in Terminal adds command-line functionality to the desktop environment by allowing users to execute supported commands and navigate directories without leaving Novux.

The new System Settings application introduces centralized configuration management. It provides a dedicated interface for managing general, appearance, desktop, notification, and system preferences. Configuration values are stored locally in JSON format, allowing settings to persist between application sessions.

Future development will focus on testing and improving the existing applications, completing the integration of System Settings, connecting appearance preferences to the desktop interface, and expanding Novux with additional built-in applications and system utilities.

## License

This project is currently under development. License details will be added in a future update.
