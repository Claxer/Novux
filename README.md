# Novux — Futuristic Desktop Environment

Novux is a Python-based desktop environment designed to simulate a modern, futuristic operating system experience. Built using **Python 3.14 and PySide6**, the project focuses on creating an interactive desktop interface with application windows, system monitoring, process management, file browsing, terminal access, system settings, notifications, system information, application launching, quick settings, power management, desktop widgets, universal search, storage analysis, startup management, note management, clipboard history, task management, and a customizable desktop appearance.

The project is currently under active development, with its desktop interface, application window management, System Monitor, Process Manager, expanded File Manager, Terminal, System Settings, Appearance Manager, Notification Center, System Information, Application Launcher, Quick Settings, System Power Menu, Universal Search, Storage Analyzer, Startup Manager, Novux Notes, Clipboard Manager, and Novux Task Manager implemented or provided in code. The Desktop Widget Center module has also been added and is awaiting desktop integration and runtime testing.

## Implemented Features

### Desktop Environment
- **Desktop Interface** — A full-screen desktop environment with a futuristic design.
- **Top Panel** — Displays system information, status indicators, application shortcuts, and a live clock.
- **Desktop Shortcuts** — Provides quick access to available applications and system utilities.
- **Application Dock** — A dock for launching applications and system utilities.
- **Dark Theme** — A modern dark interface with cyan and blue accents.
- **Application Integration** — Connects built-in applications to the desktop environment.
- **Desktop Settings Integration** — Applies saved preferences to desktop interface elements.
- **Quick Access Controls** — Provides direct access to the Application Launcher, Quick Settings, and Power Menu from the top panel.
- **Universal Search Integration** — Connects the Universal Search interface to the main desktop environment.
- **Keyboard Shortcut** — Provides quick access to Universal Search using `Ctrl + Space`.
- **Storage Analyzer Integration** — Adds Storage Analyzer to the desktop shortcuts, dock, and application window management system.
- **Startup Manager Integration** — Adds Startup Manager to the desktop shortcuts, dock, and application window management system.
- **Personal Productivity Integration** — Desktop integration code for Novux Notes, Clipboard Manager, and Novux Task Manager has been discussed and provided separately. Their actual integration still needs verification.

### Window Management
- **Multiple Application Windows** — Open and manage multiple application windows.
- **Window Movement** — Drag windows around the desktop.
- **Window Resizing** — Adjust application window dimensions.
- **Minimize and Maximize** — Control application window states.
- **Window Closing** — Close individual application windows.
- **Window Reuse** — Selecting an already-open application activates its existing window.
- **Updated Desktop Integration** — Connects built-in applications, including Universal Search, Storage Analyzer, and Startup Manager, to the desktop window management system. Integration of Novux Notes, Clipboard Manager, and Novux Task Manager remains subject to verification.

### Application Launcher
- **Application Launcher Module** — Provides a dedicated application launcher interface.
- **Desktop Integration** — Opens the launcher from the top panel and application dock.
- **Application Listing** — Organizes available applications into individual application entries.
- **Application Cards** — Displays application icons, names, descriptions, and categories.
- **Application Search** — Filters applications using their names, descriptions, or categories.
- **Application Selection** — Emits an application identifier when an application is selected.
- **Application Launching** — Opens selected applications through the existing desktop window manager.
- **Window Integration** — Closes the launcher after an application is selected.
- **Built-in Application Entries** — Includes Dashboard, File Manager, Terminal, Process Manager, System Monitor, System Information, Notifications, and Settings.

*Note: Storage Analyzer and Startup Manager have been integrated into the desktop shortcuts and dock. Their addition to the Application Launcher's internal application entries is still pending. Novux Notes, Clipboard Manager, and Novux Task Manager also need to be added to its internal application entries.*

### Universal Search
- **Universal Search Module** — Provides a centralized search interface for accessing applications and files.
- **Desktop Integration** — Connects Universal Search to the main desktop environment.
- **Keyboard Shortcut** — Opens Universal Search using `Ctrl + Space`.
- **Application Search** — Searches through available built-in Novux applications.
- **File and Folder Search** — Searches for files and folders in selected common Windows user directories.
- **Application Launching** — Allows users to select search results and open the corresponding Novux application.
- **File Opening** — Opens selected files using their default Windows applications.
- **Folder Access** — Opens selected folders through Windows.
- **Search Suggestions** — Displays matching results while the user types.
- **Keyboard Navigation** — Supports selecting and opening search results using the keyboard.
- **Background File Search** — Performs file-search operations using a background worker to help keep the interface responsive.
- **Search Result Filtering** — Filters results according to the entered search query.
- **Desktop Window Integration** — Uses the existing desktop application management system when launching applications from search.

*Note: Universal Search and its desktop integration have been provided in code. Runtime testing is still required to confirm keyboard shortcuts, application launching, file searching, and file opening. File searching is limited to the directories configured in the module. Storage Analyzer, Startup Manager, Novux Notes, Clipboard Manager, and Novux Task Manager still need to be added to Universal Search's internal application list.*

### Quick Settings
- **Quick Settings Interface** — Provides a dedicated interface for frequently used desktop preferences.
- **Desktop Integration** — Opens Quick Settings from the top panel and application dock.
- **System Overview** — Displays CPU and RAM usage through live progress indicators.
- **Automatic System Updates** — Refreshes CPU and memory information every two seconds.
- **Manual Refresh** — Allows users to manually refresh system usage information.
- **Desktop Shortcut Controls** — Enable or disable desktop shortcuts.
- **Clock Controls** — Enable or disable the desktop clock.
- **System Status Controls** — Show or hide desktop system status indicators.
- **Notification Controls** — Enable or disable notifications.
- **Theme Selection** — Switch between Dark and Light themes.
- **Accent Color Selection** — Choose between Cyan, Blue, Purple, and Green.
- **Settings Integration** — Uses the shared Settings Manager to save preference changes.
- **Live Desktop Updates** — Sends settings change signals to the desktop so supported preferences can be applied immediately.

*Note: Quick Settings has been integrated into the desktop interface. Individual controls and their runtime behavior still require testing.*

### System Power Menu
- **Power Menu Module** — Provides a dedicated interface for managing the Novux desktop session.
- **Desktop Integration** — Opens the Power Menu through a dedicated button on the top panel.
- **Lock Screen Option** — Provides a simulated lock screen action.
- **Sleep Mode Option** — Provides a simulated sleep mode action.
- **Restart Novux** — Requests confirmation before restarting the Novux application.
- **Shut Down Novux** — Requests confirmation before closing the Novux application.
- **Action Signals** — Uses signals to communicate selected power actions to the main desktop.
- **Confirmation Dialogs** — Helps prevent accidental restarts and shutdowns.
- **Application-Level Power Management** — Power actions operate on the Novux application rather than shutting down or restarting Windows.

*Note: Lock Screen and Sleep Mode currently display simulated responses. They do not yet lock the Windows session or suspend the computer. Restart and Shut Down are designed to restart or close Novux only. Runtime testing is still required.*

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
- **Appearance Manager** — Provides a dedicated module for applying saved appearance preferences.
- **Theme Selection** — Provides Dark and Light interface options.
- **Accent Colors** — Offers Cyan, Blue, Purple, and Green accent color choices.
- **Wallpaper Preferences** — Provides Default, Midnight, and Deep Space desktop background options.
- **Dynamic QSS Styling** — Updates stylesheet colors based on selected appearance preferences.
- **Workspace Customization** — Applies the selected background color to the desktop workspace.
- **Main Stylesheet** — Uses `styles.qss` for the main desktop and application styling.
- **Settings Stylesheet** — Uses a separate QSS file for styling the System Settings interface.
- **Persistent Preferences** — Reads saved appearance settings from the centralized JSON configuration.

*Note: Wallpaper choices currently use background colors rather than image files. Appearance customization has been implemented in code and still requires further runtime testing and visual refinement.*

### Notification System
- **Notification Manager** — Provides a centralized module for managing desktop notifications.
- **Notification Center** — Provides a dedicated application window for viewing notifications.
- **Notification Access** — Adds a notification entry point to the desktop interface.
- **Unread Notification Count** — Displays an unread notification counter on the desktop.
- **Notification Updates** — Uses signals to notify the desktop when notification data changes.
- **Notification Settings Integration** — Connects notification visibility and availability to the notification preference in System Settings.

*Note: Notification display, unread counter updates, and notification generation from other applications still require runtime testing and further integration.*

### System Information
- **System Information Interface** — Provides a dedicated application for viewing computer information.
- **Operating System Details** — Displays operating system and version information.
- **Processor Information** — Shows processor details and available CPU cores.
- **Memory Information** — Displays RAM information and usage.
- **Storage Information** — Provides information about system storage.
- **Network Information** — Displays available network interfaces and IP information.
- **Device Information** — Shows the computer hostname and Python version.
- **System Uptime** — Displays how long the system has been running.
- **Refresh Information** — Allows users to refresh displayed system information.
- **Copy System Report** — Provides an option to copy the system information report.

### Desktop Widget Center
- **Desktop Widget Module** — Introduces a dedicated widget interface for displaying useful system information.
- **Digital Clock** — Displays the current time with a live clock.
- **Date Display** — Shows the current date.
- **CPU Usage Widget** — Displays processor utilization through a progress indicator.
- **Memory Usage Widget** — Displays RAM utilization and memory information.
- **Storage Usage Widget** — Displays system drive utilization.
- **System Information Widget** — Presents additional system details.
- **System Uptime** — Displays how long the computer has been running.
- **Automatic Updates** — Refreshes clock and system resource information every two seconds.
- **Manual Refresh** — Includes a refresh control for updating displayed information.
- **Widget Card Layout** — Organizes information into separate cards using the Novux dark visual style.

*Note: The Desktop Widget Center module has been added in code. Desktop integration and runtime testing are still pending.*

### Storage Analyzer
- **Storage Analyzer Interface** — Provides a dedicated application for inspecting available disk space.
- **Drive Detection** — Detects accessible disk partitions using `psutil`.
- **Drive Overview** — Displays total capacity, used space, available free space, and percentage utilization.
- **Disk Usage Indicator** — Displays drive utilization through a progress bar.
- **Drive Refresh** — Allows users to refresh the list of detected drives.
- **Folder Selection** — Allows users to choose a folder for storage analysis.
- **Background Folder Scanning** — Uses a separate `QThread` worker to scan folders without blocking the main interface.
- **Folder Size Calculation** — Calculates the combined size of files found in the selected folder.
- **File and Folder Counting** — Displays the number of scanned files and folders.
- **Largest Files** — Identifies and displays up to 15 of the largest files found during a scan.
- **Folder Size Breakdown** — Organizes storage usage by the first-level folders inside the selected directory.
- **Scan Progress Updates** — Displays scanning status and progress information.
- **Error Handling** — Handles inaccessible files and folders during scanning.
- **Desktop Integration** — Opens Storage Analyzer through a dedicated desktop shortcut and dock entry.
- **Window Management Integration** — Uses the existing Novux desktop window management system.

*Note: Storage Analyzer has been added in code and connected to the desktop. Runtime testing is still required. The application scans only the folder selected by the user and does not delete or modify files.*

### Startup Manager
- **Startup Manager Interface** — Provides a dedicated application for inspecting Windows startup entries.
- **Registry Inspection** — Reads startup application entries from selected Windows Run registry locations.
- **Startup Folder Inspection** — Checks the current user's and all users' Windows Startup folders.
- **Application Listing** — Displays detected startup entries in a table.
- **Startup Information** — Shows application names, sources, commands or locations, and entry types.
- **Startup Search** — Filters startup entries using the entered search query.
- **Manual Refresh** — Allows users to refresh the displayed startup entries.
- **Open Startup Location** — Provides an option to open the parent folder of a selected Startup Folder entry.
- **Read-Only Operation** — Does not disable, delete, or modify startup entries or Windows registry values.
- **Desktop Integration** — Opens Startup Manager through a dedicated desktop shortcut and dock entry.
- **Window Management Integration** — Uses the existing Novux desktop window management system.

*Note: Startup Manager has been added in code and connected to the desktop. Runtime testing is still required. Registry entries are inspected in read-only mode, and their displayed commands are not executed by the application.*

### Novux Notes
- **Notes Interface** — Provides a dedicated application for creating and managing personal notes.
- **Resizable Split Layout** — Separates the saved-notes list from the note editor using a resizable panel.
- **Create Notes** — Allows users to create new notes.
- **Edit Notes** — Allows users to update existing note titles and content.
- **Save Notes** — Stores note information locally in JSON format.
- **Delete Notes** — Allows users to remove unwanted notes after confirmation.
- **Note Search** — Filters saved notes using their titles and content.
- **Recent Update Sorting** — Displays notes in descending order based on their last updated timestamps.
- **Note Identification** — Assigns a unique identifier to each note.
- **Timestamps** — Stores creation and update timestamps for each note.
- **Save Feedback** — Displays status messages when notes are saved, deleted, or when there is nothing to save.
- **Local Data Storage** — Uses `data/notes.json` to store saved notes.
- **Safe File Writing** — Writes note data to a temporary file before replacing the existing JSON file.
- **Local Storage** — Keeps saved notes on the local computer.

*Note: The current `apps/notes.py` module provides the note-taking interface and local storage functionality. It does not implement automatic background saving, pinned notes, tags, or desktop shortcuts. Desktop window integration, Application Launcher integration, Universal Search integration, and runtime testing still need to be completed and verified.*

### Clipboard Manager
- **Clipboard Manager Interface** — Provides a dedicated application for viewing and managing copied text.
- **Clipboard Capture** — Captures text copied while the Clipboard Manager is open and capture is enabled.
- **Capture Controls** — Allows users to pause and resume clipboard capture.
- **Clipboard History** — Stores up to 100 clipboard text entries.
- **Duplicate Prevention** — Prevents consecutive duplicate entries from being added to history.
- **Clipboard Search** — Filters saved entries using their text content.
- **Copy Saved Entries** — Allows users to copy a selected history entry back to the system clipboard.
- **Delete Entries** — Allows users to remove individual clipboard history entries.
- **Clear History** — Provides an option to delete the saved clipboard history.
- **Local Data Storage** — Uses `data/clipboard_history.json` to store clipboard entries.

*Note: Clipboard Manager has been provided in code. Clipboard capture is limited to text and is connected while the application is open. Clipboard history is stored as plain text, so users should avoid capturing passwords and other sensitive information. Desktop integration, Application Launcher integration, Universal Search integration, and runtime testing still need to be completed and verified.*

### Novux Task Manager
- **Task Manager Interface** — Provides a dedicated application for organizing and tracking tasks.
- **Create Tasks** — Allows users to create tasks with a title and description.
- **Edit Tasks** — Allows users to update existing task information.
- **Task Priorities** — Supports Low, Medium, and High priority levels.
- **Due Dates** — Allows users to assign due dates to tasks.
- **Task Completion** — Allows users to mark tasks as completed or pending.
- **Task Filtering** — Displays all tasks, pending tasks, or completed tasks.
- **Task Search** — Filters tasks using their titles and descriptions.
- **Task Statistics** — Displays total, pending, and completed task counts.
- **Task Sorting** — Organizes tasks by completion status and due date.
- **Delete Tasks** — Allows users to remove selected tasks after confirmation.
- **Timestamps** — Stores creation and update timestamps.
- **Local Data Storage** — Uses `data/tasks.json` to store task information.

*Note: Novux Task Manager has been provided in code. Desktop integration, Application Launcher integration, Universal Search integration, and runtime testing still need to be completed and verified.*

## Technologies Used

- **Python 3.14** — Main programming language.
- **PySide6** — Desktop application framework.
- **Qt Style Sheets (QSS)** — Interface styling and customization.
- **psutil** — System monitoring, process management, and disk information.
- **QThread** — Background file searching and storage scanning.
- **Windows Registry (`winreg`)** — Read-only inspection of startup entries.
- **JSON** — Local settings, notifications, notes, clipboard history, and task storage.
- **UUID** — Unique identifiers for notes, clipboard entries, and tasks.
- **Visual Studio Code** — Development environment.

## Project Structure

```text
Novux/
├── main.py
├── apps/
│   ├── __init__.py
│   ├── application_launcher.py
│   ├── universal_search.py
│   ├── quick_settings.py
│   ├── power_menu.py
│   ├── desktop_widgets.py
│   ├── storage_analyzer.py
│   ├── storage_scan_worker.py
│   ├── startup_manager.py
│   ├── notes.py
│   ├── clipboard_manager.py
│   ├── task_manager.py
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
│   ├── file_manager_tools/
│   │   ├── __init__.py
│   │   ├── file_operations.py
│   │   ├── file_properties.py
│   │   ├── file_context_menu.py
│   │   └── file_search.py
├── desktop/
│   ├── __init__.py
│   └── desktop.py
├── resources/
│   ├── styles.qss
│   └── settings_styles.qss
├── data/
│   ├── settings.json
│   ├── notifications.json
│   ├── notes.json
│   ├── clipboard_history.json
│   └── tasks.json
├── requirements.txt
└── README.md
```

*Note: The `data/` directory and its JSON files are generated automatically by the relevant Novux managers when they initialize and save application data. Some files may not exist until the corresponding application has saved information.*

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
| Desktop Interface | Updated in Code |
| Dark Theme and Styling | Implemented |
| Top Panel and Live Clock | Completed |
| Desktop Shortcuts | Updated in Code |
| Application Dock | Updated in Code |
| Window Management | Completed |
| Updated Desktop Integration | Implemented in Code |
| Application Launcher Module | Implemented |
| Application Launcher Search | Implemented in Code |
| Application Launcher Cards | Implemented in Code |
| Application Launcher Desktop Integration | Integrated |
| Application Launcher Runtime Testing | Pending |
| Universal Search Module | Implemented in Code |
| Universal Search Application Search | Implemented in Code |
| Universal Search File and Folder Search | Implemented in Code |
| Universal Search Keyboard Shortcut | Implemented in Code |
| Universal Search Desktop Integration | Implemented in Code |
| Universal Search File Opening | Implemented in Code |
| Universal Search Runtime Testing | Pending |
| Quick Settings Module | Implemented |
| Quick Settings Desktop Integration | Integrated |
| Quick Settings System Overview | Implemented in Code |
| Quick Settings Desktop Controls | Implemented in Code |
| Quick Settings Appearance Controls | Implemented in Code |
| Quick Settings Runtime Testing | Pending |
| System Power Menu | Implemented |
| Power Menu Desktop Integration | Integrated in Code |
| Lock Screen Action | Simulated |
| Sleep Mode Action | Simulated |
| Restart Novux Action | Implemented in Code |
| Shut Down Novux Action | Implemented in Code |
| Power Menu Runtime Testing | Pending |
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
| Desktop Widget Center Module | Added in Code |
| Desktop Widget Clock and Date | Implemented in Code |
| Desktop Widget CPU, RAM, and Storage | Implemented in Code |
| Desktop Widget System Information | Implemented in Code |
| Desktop Widget Automatic Refresh | Implemented in Code |
| Desktop Widget Desktop Integration | Pending |
| Desktop Widget Runtime Testing | Pending |
| Storage Analyzer Module | Added in Code |
| Storage Analyzer Drive Detection | Implemented in Code |
| Storage Analyzer Disk Usage Overview | Implemented in Code |
| Storage Analyzer Background Folder Scanning | Implemented in Code |
| Storage Analyzer Largest Files | Implemented in Code |
| Storage Analyzer Folder Breakdown | Implemented in Code |
| Storage Analyzer Desktop Integration | Implemented in Code |
| Storage Analyzer Launcher Integration | Pending |
| Storage Analyzer Universal Search Integration | Pending |
| Storage Analyzer Runtime Testing | Pending |
| Startup Manager Module | Added in Code |
| Startup Manager Registry Inspection | Implemented in Code |
| Startup Manager Startup Folder Inspection | Implemented in Code |
| Startup Manager Search and Filtering | Implemented in Code |
| Startup Manager Read-Only Operation | Implemented in Code |
| Startup Manager Desktop Integration | Implemented in Code |
| Startup Manager Launcher Integration | Pending |
| Startup Manager Universal Search Integration | Pending |
| Startup Manager Runtime Testing | Pending |
| Novux Notes Module | Provided in Code |
| Novux Notes Create and Edit | Implemented in Code |
| Novux Notes Search and Delete | Implemented in Code |
| Novux Notes Recent Update Sorting | Implemented in Code |
| Novux Notes Creation and Update Timestamps | Implemented in Code |
| Novux Notes Temporary-File Saving | Implemented in Code |
| Novux Notes JSON Storage | Implemented in Code |
| Novux Notes Desktop Integration | Pending |
| Novux Notes Launcher Integration | Pending |
| Novux Notes Universal Search Integration | Pending |
| Novux Notes Runtime Testing | Pending |
| Clipboard Manager Module | Provided in Code |
| Clipboard Text Capture | Implemented in Code |
| Clipboard Capture Pause and Resume | Implemented in Code |
| Clipboard History Search and Copy | Implemented in Code |
| Clipboard History Delete and Clear | Implemented in Code |
| Clipboard History JSON Storage | Implemented in Code |
| Clipboard Manager Desktop Integration | Pending Verification |
| Clipboard Manager Launcher Integration | Pending |
| Clipboard Manager Universal Search Integration | Pending |
| Clipboard Manager Runtime Testing | Pending |
| Novux Task Manager Module | Provided in Code |
| Task Creation and Editing | Implemented in Code |
| Task Priorities and Due Dates | Implemented in Code |
| Task Completion Tracking | Implemented in Code |
| Task Search and Filtering | Implemented in Code |
| Task Statistics | Implemented in Code |
| Task JSON Storage | Implemented in Code |
| Novux Task Manager Desktop Integration | Pending Verification |
| Novux Task Manager Launcher Integration | Pending |
| Novux Task Manager Universal Search Integration | Pending |
| Novux Task Manager Runtime Testing | Pending |
| Expanded Desktop QSS Styling | Implemented |
| Appearance Runtime Testing | Pending |
| Notification Runtime Testing | Pending |
| System Information Runtime Testing | Pending |

## Project Status

Novux is currently in active development. The project has progressed from a basic desktop interface into a desktop environment simulator with multiple built-in applications and system utilities.

The current implementation includes desktop window management, system monitoring, process management, an expanded File Manager, a built-in Terminal, System Settings, appearance customization, a Notification Center, a System Information application, and a System Power Menu.

The Application Launcher is integrated into the main desktop interface and provides a dedicated application browsing and search experience. Users can access it from the top panel or application dock and launch available applications through the existing window management system.

Universal Search introduces a centralized search interface for accessing applications and files from the Novux desktop. It can be opened using `Ctrl + Space`, allowing users to search for built-in applications and files or folders in configured Windows user directories. Search results can be selected using the keyboard or mouse. Applications are opened through the desktop window manager, while files and folders are opened through their associated Windows applications. File searching is designed to run in the background to help keep the desktop responsive. Runtime testing is still required.

Quick Settings has also been integrated into the desktop. It provides quick access to system usage information, desktop visibility controls, notification preferences, theme selection, and accent color customization. It uses the shared Settings Manager to store preference changes.

The expanded File Manager introduces additional file management functionality, including creating, renaming, copying, moving, deleting, searching, and viewing properties of files and folders. Its functionality is organized into separate modules to improve project structure and maintainability.

The built-in Terminal adds command-line functionality to the desktop environment by allowing users to execute supported commands and navigate directories without leaving Novux.

The System Settings application introduces centralized configuration management. It provides a dedicated interface for managing general, appearance, desktop, notification, and system preferences. Configuration values are stored locally in JSON format, allowing settings to persist between application sessions.

The Appearance Manager connects appearance preferences to the desktop interface. Users can select themes, accent colors, and wallpaper preferences. These choices are applied through dynamically updated Qt Style Sheets (QSS), with further runtime testing and visual refinement still required.

The Notification System introduces a centralized notification manager and a dedicated Notification Center. The desktop interface includes notification access and an unread notification counter. Further work is required to test notification behavior and connect notification generation to other applications.

The System Information application expands Novux's system utilities by presenting operating system, processor, memory, storage, network, device, and uptime information. It also includes options to refresh the displayed information and copy a system report.

The System Power Menu adds a dedicated power interface accessible from the desktop's top panel. It provides options for simulated locking and sleep behavior, restarting Novux, and shutting down the Novux application. Confirmation dialogs are included for restart and shutdown actions. These features are designed to manage the Novux application and do not directly control Windows power states.

The Desktop Widget Center introduces a separate interface for viewing frequently needed information. It includes a digital clock, date display, CPU usage, RAM usage, storage usage, system information, and system uptime. Resource information is refreshed automatically, with an additional manual refresh option. The module uses the Novux visual style and is awaiting integration into the main desktop interface and runtime testing.

The Storage Analyzer expands Novux's system utilities by providing an overview of available drives and their storage utilization. Users can select folders to scan, view their total size, count files and folders, identify the largest files, and inspect a folder size breakdown. Folder scanning is handled by a background worker to help keep the interface responsive. The application is connected to the desktop through its own shortcut, dock entry, and application window integration. Runtime testing is still required.

The Startup Manager introduces a read-only way to inspect applications configured to launch with Windows. It reads selected Windows Run registry locations and the current user's and all users' Startup folders. Users can search through the detected entries, inspect their sources and commands, and open the location of Startup Folder entries. It does not modify registry values or disable startup applications. The application is connected to the desktop through its own shortcut, dock entry, and application window integration. Runtime testing is still required.

Novux Notes introduces a personal note-taking application within the desktop environment. The current `apps/notes.py` module provides a resizable split interface with a saved-notes list and note editor. Users can create, edit, search, save, and delete notes. Notes are sorted by their most recent update, and each note has a unique identifier along with creation and update timestamps. Note data is stored locally in `data/notes.json`. The module writes through a temporary file before replacing the saved JSON file. Desktop window integration, Application Launcher integration, Universal Search integration, and runtime testing remain pending. Automatic background saving, pinned notes, and tags are not currently included.

The Clipboard Manager introduces a way to manage recently copied text within Novux. It captures text while the application is open and capture is enabled, stores up to 100 entries, and provides controls to pause or resume capture. Users can search saved entries, copy selected entries back to the clipboard, delete individual entries, or clear the history. Clipboard history is stored locally in `data/clipboard_history.json`. Since clipboard history is stored as plain text, users should avoid capturing sensitive information such as passwords. Desktop integration and runtime testing still require verification.

The Novux Task Manager introduces a productivity tool for organizing tasks. Users can create and edit tasks, add descriptions, assign Low, Medium, or High priorities, set due dates, and mark tasks as completed or pending. It also provides search, status filters, task statistics, and deletion controls. Task information is stored locally in `data/tasks.json`. Desktop integration and runtime testing still require verification.

The desktop update has included proposed code for connecting Novux Notes, Clipboard Manager, and Novux Task Manager to the desktop window management system, desktop shortcuts, and application dock. These connections still need to be checked against the current desktop source code. Their addition to the Application Launcher's and Universal Search's internal application lists remains pending.

Novux remains under active development, with further work focused on completing application integration, testing existing modules, improving application interactions, refining the interface, and expanding the functionality of the desktop environment.
