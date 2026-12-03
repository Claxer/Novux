# Novux — Futuristic Desktop Environment

Novux is a Python-based desktop environment designed to simulate a modern, futuristic operating system experience. Built using **Python 3.14 and PySide6**, the project focuses on creating an interactive desktop interface with application windows, system monitoring, process management, file browsing, terminal access, system settings, notifications, system information, application launching, and a customizable desktop appearance.

The project is currently under active development, with its desktop interface, application window management, System Monitor, Process Manager, expanded File Manager, Terminal, System Settings, Appearance Manager, Notification Center, System Information, and initial Application Launcher implementation.

## Implemented Features

### Desktop Environment
- **Desktop Interface** — A full-screen desktop environment with a futuristic design.
- **Top Panel** — Displays system information, status indicators, and a live clock.
- **Desktop Shortcuts** — Provides quick access to available applications.
- **Application Dock** — A dock for launching applications.
- **Dark Theme** — A modern dark interface with cyan and blue accents.
- **Application Integration** — Connects built-in applications to the desktop environment.
- **Desktop Settings Integration** — Applies saved preferences to desktop interface elements.

### Window Management
- **Multiple Application Windows** — Open and manage multiple application windows.
- **Window Movement** — Drag windows around the desktop.
- **Window Resizing** — Adjust application window dimensions.
- **Minimize and Maximize** — Control application window states.
- **Window Closing** — Close individual application windows.
- **Window Reuse** — Selecting an already-open application activates its existing window.

### Application Launcher
- **Application Launcher Module** — Introduces a dedicated application launcher interface.
- **Application Listing** — Organizes available applications into individual application entries.
- **Application Cards** — Displays application icons, names, descriptions, and categories.
- **Application Search** — Filters applications using their names, descriptions, or categories.
- **Application Selection** — Emits an application identifier when an application is selected.
- **Built-in Application Entries** — Includes entries for Dashboard, File Manager, Terminal, Process Manager, System Monitor, System Information, Notifications, and Settings.

*Note: The Application Launcher module has been created. Connecting it to the main desktop interface and testing application launching are still pending.*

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
- **Settings Change Signals** — Notifies the desktop when a setting is changed so that the interface can be updated.
- **Desktop Integration** — Connects desktop visibility preferences to the main desktop interface.

### Appearance Customization
- **Appearance Manager** — Introduces a dedicated module for applying saved appearance preferences.
- **Theme Selection** — Provides Dark and Light interface options.
- **Accent Colors** — Offers Cyan, Blue, Purple, and Green accent color choices.
- **Wallpaper Preferences** — Provides Default, Midnight, and Deep Space desktop background options.
- **Dynamic QSS Styling** — Updates stylesheet colors based on selected appearance preferences.
- **Workspace Customization** — Applies the selected background color to the desktop workspace.
- **Settings Stylesheet** — Uses a separate QSS file for styling the System Settings interface.
- **Persistent Preferences** — Reads saved appearance settings from the centralized JSON configuration.

*Note: Wallpaper choices currently use background colors rather than image files. Appearance customization has been implemented in code but still requires runtime testing and visual refinement.*

### Notification System
- **Notification Manager** — Introduces a centralized module for managing desktop notifications.
- **Notification Center** — Provides a dedicated application window for viewing notifications.
- **Notification Access** — Adds a notification entry point to the desktop interface.
- **Unread Notification Count** — Displays an unread notification counter on the desktop.
- **Notification Updates** — Uses signals to notify the desktop when notification data changes.
- **Notification Settings Integration** — Connects notification visibility and availability to the notification preference in System Settings.

*Note: Notification display, unread counter updates, and notification generation from other applications still require runtime testing and further integration.*

### System Information
- **System Information Interface** — Introduces a dedicated application for viewing computer information.
- **Operating System Details** — Displays operating system and version information.
- **Processor Information** — Shows processor details and available CPU cores.
- **Memory Information** — Displays RAM information and usage.
- **Storage Information** — Provides information about system storage.
- **Network Information** — Displays available network interfaces and IP information.
- **Device Information** — Shows the computer hostname and Python version.
- **System Uptime** — Displays how long the system has been running.
- **Refresh Information** — Allows users to refresh displayed system information.
- **Copy System Report** — Provides an option to copy the system information report.

*Note: System Information has been added as an application module and still requires runtime testing.*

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
│   ├── application_launcher.py
│   ├── system_monitor.py
│   ├── process_manager.py
│   ├── file_manager.py
│   ├── terminal.py
│   ├── settings_manager.py
│   ├── settings_panel.py
│   ├── appearance_manager.py
│   ├── notification_manager.py
│   ├── notification_center.py
│   ├── system_information.py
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
│   ├── styles.qss
│   └── settings_styles.qss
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
| Dark Theme and Styling | Implemented |
| Top Panel and Live Clock | Completed |
| Desktop Shortcuts | Completed |
| Application Dock | Completed |
| Window Management | Completed |
| Application Launcher Module | Initial Implementation |
| Application Launcher Search | Implemented in Code |
| Application Launcher Cards | Implemented in Code |
| Application Launcher Desktop Integration | Pending |
| Application Launcher Runtime Testing | Pending |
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
| Appearance Manager | Initial Implementation |
| Theme Customization | Implemented in Code |
| Accent Color Customization | Implemented in Code |
| Wallpaper Preferences | Implemented in Code |
| Dynamic QSS Styling | Implemented in Code |
| Settings Stylesheet | Implemented |
| Notification Manager | Initial Implementation |
| Notification Center | Initial Implementation |
| Notification Counter Integration | Implemented in Code |
| Notification Settings Integration | Implemented in Code |
| System Information | Initial Implementation |
| System Information Desktop Integration | Implemented in Code |
| Expanded Desktop QSS Styling | Implemented |
| Full Settings Integration | In Progress |
| Appearance Runtime Testing | Pending |
| Notification Runtime Testing | Pending |
| System Information Runtime Testing | Pending |

## Project Status

Novux is currently in active development. The project has progressed from a basic desktop interface into a desktop environment simulator with multiple built-in applications and system utilities.

The current implementation includes desktop window management, system monitoring, process management, an expanded File Manager, a built-in Terminal, System Settings, appearance customization, a Notification Center, and a System Information application. An initial Application Launcher module has also been created.

The expanded File Manager introduces additional file management functionality, including creating, renaming, copying, moving, deleting, searching, and viewing properties of files and folders. Its functionality is organized into separate modules to improve project structure and maintainability.

The built-in Terminal adds command-line functionality to the desktop environment by allowing users to execute supported commands and navigate directories without leaving Novux.

The System Settings application introduces centralized configuration management. It provides a dedicated interface for managing general, appearance, desktop, notification, and system preferences. Configuration values are stored locally in JSON format, allowing settings to persist between application sessions.

The Appearance Manager connects appearance preferences to the desktop interface. Users can select themes, accent colors, and wallpaper preferences. These choices are applied through dynamically updated Qt Style Sheets (QSS), with further runtime testing and visual refinement still required.

The Notification System introduces a centralized notification manager and a dedicated Notification Center. The desktop interface includes notification access and an unread notification counter. Further work is required to test notification behavior and connect notification generation to other applications.

The System Information application expands Novux's system utilities by presenting operating system, processor, memory, storage, network, device, and uptime information. It also includes options to refresh the displayed information and copy a system report.

The Application Launcher introduces a dedicated interface for browsing and searching available Novux applications. Its initial implementation includes application cards with icons, names, descriptions, and categories, along with a search field that filters the application list. The next development step is to integrate the launcher with the main desktop so selected applications can open through the existing window management system.

The desktop stylesheet has also been expanded to support the additional applications and interface elements, including the Notification Center and System Information.

Future development will focus on testing and improving the existing applications, integrating the Application Launcher, completing the integration of System Settings and notifications, refining appearance customization, and expanding Novux with additional built-in applications and system utilities.

## License

This project is currently under development. License details will be added in a future update.
