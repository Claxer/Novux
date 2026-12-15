# Novux — Futuristic Desktop Environment

Novux is a Python-based desktop environment designed to simulate a modern, futuristic operating system experience. Built using **Python 3.14 and PySide6**, the project focuses on creating an interactive desktop interface with application windows, system monitoring, process management, file browsing, terminal access, system settings, notifications, system information, application launching, quick settings, power management, desktop widgets, universal search, storage analysis, startup management, security monitoring, network management, network monitoring, calendar scheduling, system cleanup, backup management, backup history, and a customizable desktop appearance.

The project is currently under active development. Its modules include the desktop interface, application window management, System Monitor, Process Manager, expanded File Manager, Terminal, System Settings, Appearance Manager, Notification Center, System Information, Application Launcher, Quick Settings, System Power Menu, Universal Search, Storage Analyzer, Startup Manager, Security Center, Network Manager, Calendar and Scheduler, System Cleanup, Backup Manager, Network Monitor, and Backup History. The Desktop Widget Center module has also been added in code and is awaiting desktop integration and runtime testing.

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
- **Storage Analyzer Integration** — Adds Storage Analyzer to the desktop application management system.
- **Startup Manager Integration** — Adds Startup Manager to the desktop application management system.
- **Security Center Integration** — Adds Security Center to the desktop application management system.
- **Network Manager Integration** — Connects Network Manager to the desktop application management system and provides a desktop shortcut.
- **Calendar and Scheduler Integration** — Connects Calendar and Scheduler to the desktop application management system and provides a desktop shortcut.
- **System Cleanup Integration** — Connects System Cleanup to the desktop application management system and provides a desktop shortcut.
- **Backup Manager Integration** — Connects Backup Manager to the desktop application management system and provides a desktop shortcut.
- **Network Monitor Integration** — Adds Network Monitor to the desktop application registry and application-opening logic.
- **Backup History Integration** — Adds Backup History to the desktop application registry and application-opening logic.
- **Expanded Application Access** — Adds access to additional utilities through the desktop shortcuts and Application Launcher.
- **Startup Application Mapping** — Includes newer application identifiers in the desktop startup application mapping.

### Window Management

- **Multiple Application Windows** — Open and manage multiple application windows.
- **Window Movement** — Drag windows around the desktop.
- **Window Resizing** — Adjust application window dimensions.
- **Minimize and Maximize** — Control application window states.
- **Window Closing** — Close individual application windows.
- **Window Reuse** — Selecting an already-open application activates its existing window.
- **Application Window Identification** — Uses application identifiers to recognize and reuse existing application windows.
- **Window Positioning** — Positions newly opened application windows with an offset to help separate overlapping windows.
- **Updated Desktop Integration** — Connects built-in applications to the desktop window management system, including Universal Search, Storage Analyzer, Startup Manager, Security Center, Network Manager, Calendar and Scheduler, System Cleanup, Backup Manager, Network Monitor, and Backup History.

### Application Launcher

- **Application Launcher Module** — Provides a dedicated application launcher interface.
- **Desktop Integration** — Opens the launcher from the top panel and application dock.
- **Application Listing** — Organizes available applications into individual application entries.
- **Application Cards** — Displays application icons, names, descriptions, and categories.
- **Application Search** — Filters applications using their names, descriptions, categories, and application identifiers.
- **Application Selection** — Emits an application identifier when an application is selected.
- **Application Launching** — Opens selected applications through the existing desktop window manager.
- **Window Integration** — Closes the launcher after an application is selected.
- **Application Categories** — Organizes applications into System, Utilities, Personalization, and Productivity categories.
- **Category Filtering** — Filters the application list according to the selected category.
- **Favorites** — Allows users to mark applications as favorites and view them separately.
- **Recently Opened Applications** — Keeps a list of up to eight recently opened applications.
- **Application Views** — Supports All Applications, Favorites, and Recently Opened views.
- **Persistent Launcher Preferences** — Saves favorites and recently opened applications in `data/launcher_preferences.json`.
- **Expanded Application Listing** — Includes Network Manager, Calendar and Scheduler, System Cleanup, Backup Manager, Network Monitor, and Backup History.
- **Security Center Entry** — Adds Security Center to the launcher as a System application.
- **Network Monitor Entry** — Adds Network Monitor under the System category.
- **Backup History Entry** — Adds Backup History under the Utilities category.
- **Productivity Applications** — Includes Notes, Clipboard Manager, and Task Manager under the Productivity category.
- **Utilities Category** — Includes tools such as File Manager, Terminal, Storage Analyzer, System Cleanup, Backup Manager, and Backup History.

### Universal Search

- **Universal Search Module** — Provides a centralized search interface for accessing applications, files, folders, and settings.
- **Desktop Integration** — Connects Universal Search to the main desktop environment.
- **Keyboard Shortcut** — Opens Universal Search using `Ctrl + Space`.
- **Application Search** — Searches through available built-in Novux applications.
- **File and Folder Search** — Searches for files and folders in selected common Windows user directories.
- **Application Launching** — Allows users to select search results and open the corresponding Novux application.
- **File Opening** — Opens selected files using their default Windows applications.
- **Folder Access** — Opens selected folders through Windows.
- **Search Suggestions** — Displays suggested applications when the search field is empty.
- **Keyboard Navigation** — Supports selecting and opening search results using the keyboard.
- **Background File Search** — Performs file-search operations using a background worker to help keep the interface responsive.
- **Search Result Filtering** — Filters results according to the entered search query and selected search category.
- **Search Categories** — Supports Everything, Applications, Files, and Settings filters.
- **Settings Search** — Allows users to find supported settings categories through search.
- **Search Debouncing** — Uses a short delay before starting a search to avoid launching a new search for every individual keystroke.
- **Search Result Status** — Displays search progress, the number of matching results, and messages when no results are found.
- **Application Result Details** — Displays application names, descriptions, and identifiers in the search results.
- **Desktop Window Integration** — Uses the existing desktop application management system when launching applications from search.
- **File Opening Integration** — Uses Windows default applications to open selected search results.
- **Expanded Application Search** — Includes Network Manager, Calendar and Scheduler, System Cleanup, Backup Manager, Network Monitor, and Backup History.
- **Security Center Search Entry** — Adds Security Center to the Universal Search application list.
- **Network Monitor Search Entry** — Makes Network Monitor searchable through Universal Search.
- **Backup History Search Entry** — Makes Backup History searchable through Universal Search.
- **Search Window Controls** — Provides a close button and keyboard controls for the search interface.

*Note: Universal Search searches applications and supported settings categories directly. File searching is limited to the configured common Windows user directories, including Desktop, Documents, Downloads, Pictures, Videos, and Music. The search worker has a scan limit and a maximum result count. Runtime testing is still required to confirm keyboard shortcuts, application launching, file searching, and file opening. The search list should remain synchronized with the applications available in the desktop and Application Launcher.*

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
- **Network Monitoring** — Includes network upload and download monitoring.
- **Automatic Updates** — Refreshes system statistics every second.

### Process Manager

- **Running Process List** — Displays currently running system processes.
- **Process Information** — Shows process IDs (PID), names, CPU usage, and memory consumption.
- **Process Search** — Searches for processes using their names or PIDs.
- **Manual Refresh** — Refreshes the process list when needed.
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
- **Folder Bookmarks** — Save frequently accessed folders for quicker navigation.
- **Persistent Bookmarks** — Stores folder bookmarks locally in `data/file_manager_bookmarks.json`.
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
- **Security Center Styling** — Adds dedicated QSS styling for security cards, status labels, recommendations, and action buttons.
- **New Module Styling** — Adds QSS rules intended for Network Manager, Calendar and Scheduler, System Cleanup, and Backup Manager interface elements.
- **Launcher Styling** — Includes dedicated styling for application cards, search fields, category controls, and launcher labels.
- **Universal Search Styling** — Includes styling for search results, search controls, section labels, and search status information.
- **Persistent Preferences** — Reads saved appearance settings from the centralized JSON configuration.

*Note: Wallpaper choices currently use background colors rather than image files. New module QSS selectors may need to be adjusted to match the object names used in each application. Appearance customization has been implemented in code and still requires runtime testing and visual refinement.*

### Notification System

- **Notification Manager** — Provides a centralized module for managing desktop notifications.
- **Notification Center** — Provides a dedicated application window for viewing notifications.
- **Notification Access** — Adds a notification entry point to the desktop interface.
- **Unread Notification Count** — Displays an unread notification counter on the desktop.
- **Notification Updates** — Uses signals to notify the desktop when notification data changes.
- **Notification Settings Integration** — Connects notification visibility and availability to the notification preference in System Settings.
- **Notification Categories** — Organizes notifications into supported categories, including System, Applications, Security, and Updates.
- **Security Notifications** — Allows Security Center to send notifications through the existing Notification Manager.
- **Quick Scan Notification** — Creates a Security-category notification when the Microsoft Defender Quick Scan command completes successfully.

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
- **Desktop Integration** — Opens Storage Analyzer through a dedicated desktop shortcut and application window.
- **Window Management Integration** — Uses the existing Novux desktop window management system.

*Note: Storage Analyzer scans only the folder selected by the user and does not delete or modify files. Runtime testing is still required.*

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
- **Desktop Integration** — Opens Startup Manager through a dedicated desktop shortcut and application window.
- **Window Management Integration** — Uses the existing Novux desktop window management system.

*Note: Startup Manager inspects selected startup locations in read-only mode. It does not modify registry values or disable startup applications. Runtime testing is still required.*

### Security Center

- **Security Center Interface** — Provides a dedicated dashboard for reviewing selected Windows security information.
- **Microsoft Defender Status** — Uses PowerShell to retrieve the reported Microsoft Defender antivirus status.
- **Real-Time Protection Status** — Retrieves the reported status of Microsoft Defender real-time protection.
- **Windows Firewall Monitoring** — Checks the enabled status of available Windows Firewall profiles.
- **Protection Overview** — Displays Defender, real-time protection, firewall, and Windows Update access information through separate status cards.
- **Security Recommendations** — Displays recommendations when protection is disabled or its status cannot be confirmed.
- **Windows Security Shortcut** — Provides direct access to the Windows Security application.
- **Firewall Settings Shortcut** — Provides access to Windows security settings.
- **Windows Update Shortcut** — Opens the Windows Update settings page.
- **Microsoft Defender Quick Scan** — Provides an option to request a Microsoft Defender Quick Scan through PowerShell.
- **Quick Scan Confirmation** — Requests user confirmation before starting a Quick Scan command.
- **Notification Integration** — Uses the existing Notification Manager to create a Security-category notification when the Quick Scan command completes successfully.
- **PowerShell Integration** — Uses PowerShell commands to retrieve selected Windows security information and request a Defender scan.
- **Error Handling** — Handles unavailable PowerShell commands, query failures, and command timeouts.
- **Desktop Integration** — Adds Security Center to the desktop application window management system.
- **Desktop Shortcut** — Provides direct access to Security Center from the desktop.
- **Application Launcher Integration** — Adds Security Center to the Application Launcher under the System category.
- **Universal Search Integration** — Makes Security Center searchable through Universal Search.
- **Security Interface Styling** — Adds dedicated QSS styling for security cards, status labels, recommendations, and action buttons.

*Note: Security Center is an informational interface that works with selected Windows security features. It does not replace Microsoft Defender or Windows Security. Windows Update currently opens the Windows Update settings page rather than retrieving live update status. Firewall Settings currently opens Windows security settings rather than a separate firewall-specific page. Quick Scan execution and security checks still require runtime testing. The current Quick Scan command may temporarily affect interface responsiveness.*

### Network Manager

- **Network Manager Interface** — Provides a dedicated application for viewing network interface information.
- **Network Information** — Displays available network interface information.
- **Network Traffic Monitoring** — Uses `psutil` network counters to retrieve transmitted and received data.
- **Upload and Download Information** — Provides information about network data transmission and reception.
- **Desktop Integration** — Connects Network Manager to the desktop application window management system.
- **Application Launcher Entry** — Adds Network Manager to the Application Launcher under the System category.
- **Universal Search Entry** — Adds Network Manager to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to Network Manager from the desktop.

*Note: Network traffic counters are system-wide cumulative counters rather than per-application or per-session usage. Runtime testing is required to confirm the displayed interface information and traffic calculations.*

### Calendar and Scheduler

- **Calendar and Scheduler Interface** — Provides a dedicated application for organizing scheduled events.
- **Event Management** — Supports creating and managing calendar events.
- **Local Event Storage** — Stores event information using a local JSON data file.
- **Event Listing** — Displays saved events in the application interface.
- **Event Removal** — Provides functionality for removing saved events.
- **Desktop Integration** — Connects Calendar and Scheduler to the desktop application window management system.
- **Application Launcher Entry** — Adds Calendar and Scheduler to the Application Launcher under the Productivity category.
- **Universal Search Entry** — Adds Calendar and Scheduler to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to Calendar and Scheduler from the desktop.

*Note: Calendar and Scheduler currently uses local event storage. Automatic reminders, recurring events, and advanced calendar synchronization are not yet established features. Runtime testing is required.*

### System Cleanup

- **System Cleanup Interface** — Provides a dedicated utility for reviewing temporary files.
- **Temporary File Scanning** — Scans the configured temporary directory for cleanup candidates.
- **Background Scanning** — Uses a worker thread to perform file scanning outside the main interface.
- **Cleanup Candidate Information** — Provides information about files identified during scanning.
- **File Count and Size Information** — Helps users review the temporary files found during a scan.
- **Safe Deletion Checks** — Uses path checks to help restrict deletion operations to the configured temporary directory.
- **Desktop Integration** — Connects System Cleanup to the desktop application window management system.
- **Application Launcher Entry** — Adds System Cleanup to the Application Launcher under the Utilities category.
- **Universal Search Entry** — Adds System Cleanup to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to System Cleanup from the desktop.

*Note: System Cleanup is designed around temporary-file inspection. Scanning and deletion behavior require careful runtime testing. Users should review cleanup candidates before removing files. It should not be treated as a complete Windows disk-cleanup replacement.*

### Backup Manager

- **Backup Manager Interface** — Provides a dedicated application for creating local backups.
- **Folder Selection** — Allows users to select a folder as the backup source.
- **ZIP Backup Creation** — Creates compressed ZIP archive backups of selected folders.
- **Local Backup Storage** — Stores created backups in the project's `backups` directory.
- **Background Backup Processing** — Uses a worker thread to perform backup operations outside the main interface.
- **Backup Progress Information** — Provides status information during backup creation.
- **File Handling** — Skips symbolic-link files during backup processing.
- **Desktop Integration** — Connects Backup Manager to the desktop application window management system.
- **Application Launcher Entry** — Adds Backup Manager to the Application Launcher under the Utilities category.
- **Universal Search Entry** — Adds Backup Manager to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to Backup Manager from the desktop.

*Note: Backup Manager currently creates ZIP archives from selected folders. It should not be treated as a complete automated backup or recovery system. Runtime testing is required, and users should verify that created archives contain the files they expect.*

### Network Monitor

- **Network Monitor Application Entry** — Adds a separate Network Monitor application to the Novux application list.
- **Desktop Application Registration** — Adds the `network_monitor` application identifier to the desktop application registry.
- **Application Window Integration** — Adds a dedicated Network Monitor application-opening branch to the desktop.
- **Application Launcher Integration** — Adds Network Monitor under the System category.
- **Universal Search Integration** — Adds Network Monitor to the searchable application list.
- **Startup Mapping** — Adds the Network Monitor identifier to the desktop startup application mapping.

*Note: Network Monitor is intended to provide a dedicated interface for network activity monitoring, separate from Network Manager and the network information already included in System Monitor. The desktop, launcher, and search entries have been added in code. The separate application module and its monitoring behavior must be implemented and runtime-tested before these functions can be considered complete.*

### Backup History

- **Backup History Application Entry** — Adds a separate Backup History application to the Novux application list.
- **Desktop Application Registration** — Adds the `backup_history` application identifier to the desktop application registry.
- **Application Window Integration** — Adds a dedicated Backup History application-opening branch to the desktop.
- **Application Launcher Integration** — Adds Backup History under the Utilities category.
- **Universal Search Integration** — Adds Backup History to the searchable application list.
- **Startup Mapping** — Adds the Backup History identifier to the desktop startup application mapping.

*Note: Backup History is intended to complement Backup Manager by providing a dedicated place to review previously created backup archives. Its planned functionality includes archive listing, backup information, folder access, and controlled deletion. The desktop, launcher, and search entries have been added in code. The separate application module and its archive-management behavior must be implemented and runtime-tested before these functions can be considered complete.*

## Technologies Used

- **Python 3.14** — Main programming language.
- **PySide6** — Desktop application framework.
- **Qt Style Sheets (QSS)** — Interface styling and customization.
- **psutil** — System monitoring, process management, network counters, and disk information.
- **QThread** — Background file searching, storage scanning, cleanup scanning, and backup processing.
- **PowerShell** — Retrieves selected Microsoft Defender and Windows Firewall information and requests Defender Quick Scans.
- **Windows Security URI Protocols** — Opens supported Windows security settings.
- **Windows Registry (`winreg`)** — Read-only inspection of startup entries.
- **JSON** — Local settings, launcher preferences, calendar events, and other application data storage.
- **ZIP Archives** — Used by Backup Manager to create compressed folder backups.
- **Visual Studio Code** — Development environment.

## Project Structure

```text
Novux/
├── main.py
├── desktop.py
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
│   ├── security_center.py
│   ├── network_manager.py
│   ├── network_monitor.py
│   ├── calendar_scheduler.py
│   ├── system_cleanup.py
│   ├── backup_manager.py
│   ├── backup_history.py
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
│   ├── notes.py
│   ├── clipboard_manager.py
│   ├── task_manager.py
│   └── file_manager_tools/
│       ├── __init__.py
│       ├── file_operations.py
│       ├── file_properties.py
│       ├── file_context_menu.py
│       └── file_search.py
├── resources/
│   ├── styles.qss
│   └── settings_styles.qss
├── data/
│   ├── settings.json
│   ├── notifications.json
│   ├── launcher_preferences.json
│   ├── file_manager_bookmarks.json
│   └── application data files
├── backups/
├── requirements.txt
└── README.md
```

*The project structure above represents the planned and existing main modules and directories. Some filenames and folders may differ depending on the current project version. The `data/` directory and its JSON files are generated automatically by the relevant Novux managers when they initialize and save application data. The `backups/` directory is used by Backup Manager for local ZIP archives. The Network Monitor and Backup History filenames represent the new modules intended for the latest application entries.*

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
| Application Launcher Favorites | Implemented in Code |
| Application Launcher Recent Applications | Implemented in Code |
| Application Launcher Category Filtering | Implemented in Code |
| Application Launcher Desktop Integration | Integrated in Code |
| Application Launcher Expanded Application List | Implemented in Code |
| Application Launcher Runtime Testing | Pending |
| Universal Search Module | Implemented in Code |
| Universal Search Application Search | Implemented in Code |
| Universal Search File and Folder Search | Implemented in Code |
| Universal Search Settings Search | Implemented in Code |
| Universal Search Keyboard Shortcut | Implemented in Code |
| Universal Search Desktop Integration | Implemented in Code |
| Universal Search File Opening | Implemented in Code |
| Universal Search Expanded Application List | Implemented in Code |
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
| Network Upload and Download Monitoring | Implemented in Code |
| Process Manager | Implemented |
| File Manager | Expanded Implementation |
| File Operations | Implemented |
| File Properties | Implemented |
| File Context Menu | Implemented |
| File Search | Implemented |
| File Manager Folder Bookmarks | Implemented in Code |
| File Manager Bookmark Persistence | Implemented in Code |
| Terminal | Implemented |
| Settings Manager | Implemented |
| Settings Panel | Implemented |
| JSON Settings Storage | Implemented |
| Startup Application Preferences | Implemented in Code |
| Desktop Startup Application Integration | Implemented in Code |
| Appearance Manager | Initial Implementation |
| Theme Customization | Implemented in Code |
| Accent Color Customization | Implemented in Code |
| Wallpaper Preferences | Implemented in Code |
| Dynamic QSS Styling | Implemented in Code |
| Settings Stylesheet | Implemented |
| Launcher QSS Styling | Added in Code |
| Universal Search QSS Styling | Added in Code |
| New Module QSS Styling | Added in Code |
| Notification Manager | Initial Implementation |
| Notification Center | Initial Implementation |
| Notification Counter Integration | Implemented in Code |
| Notification Settings Integration | Implemented in Code |
| Security Notification Category | Supported |
| Security Center Notification Integration | Implemented in Code |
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
| Storage Analyzer Launcher Integration | Implemented in Code |
| Storage Analyzer Runtime Testing | Pending |
| Startup Manager Module | Added in Code |
| Startup Manager Registry Inspection | Implemented in Code |
| Startup Manager Startup Folder Inspection | Implemented in Code |
| Startup Manager Search and Filtering | Implemented in Code |
| Startup Manager Read-Only Operation | Implemented in Code |
| Startup Manager Desktop Integration | Implemented in Code |
| Startup Manager Launcher Integration | Implemented in Code |
| Startup Manager Runtime Testing | Pending |
| Security Center Module | Added in Code |
| Microsoft Defender Status Check | Implemented in Code |
| Real-Time Protection Status Check | Implemented in Code |
| Windows Firewall Profile Check | Implemented in Code |
| Security Recommendations | Implemented in Code |
| Windows Security Shortcut | Implemented in Code |
| Firewall Settings Shortcut | Implemented in Code |
| Windows Update Shortcut | Implemented in Code |
| Microsoft Defender Quick Scan Command | Implemented in Code |
| Security Notification Integration | Implemented in Code |
| Security Center Desktop Integration | Implemented in Code |
| Security Center Desktop Shortcut | Implemented in Code |
| Security Center Launcher Integration | Implemented in Code |
| Security Center Universal Search Integration | Implemented in Code |
| Security Center QSS Styling | Implemented in Code |
| Security Center Runtime Testing | Pending |
| Defender Quick Scan Runtime Testing | Pending |
| Firewall Status Runtime Testing | Pending |
| Network Manager Module | Added in Code |
| Network Manager Network Information | Implemented in Code |
| Network Manager Traffic Counters | Implemented in Code |
| Network Manager Desktop Integration | Implemented in Code |
| Network Manager Desktop Shortcut | Implemented in Code |
| Network Manager Launcher Integration | Implemented in Code |
| Network Manager Universal Search Integration | Implemented in Code |
| Network Manager Runtime Testing | Pending |
| Calendar and Scheduler Module | Added in Code |
| Calendar Event Storage | Implemented in Code |
| Calendar Event Listing | Implemented in Code |
| Calendar Event Removal | Implemented in Code |
| Calendar Desktop Integration | Implemented in Code |
| Calendar Desktop Shortcut | Implemented in Code |
| Calendar Launcher Integration | Implemented in Code |
| Calendar Universal Search Integration | Implemented in Code |
| Calendar Runtime Testing | Pending |
| System Cleanup Module | Added in Code |
| Temporary File Scanning | Implemented in Code |
| Background Cleanup Scanning | Implemented in Code |
| Cleanup Candidate Review | Implemented in Code |
| Cleanup Path Checks | Implemented in Code |
| Cleanup Desktop Integration | Implemented in Code |
| Cleanup Desktop Shortcut | Implemented in Code |
| Cleanup Launcher Integration | Implemented in Code |
| Cleanup Universal Search Integration | Implemented in Code |
| Cleanup Runtime Testing | Pending |
| Backup Manager Module | Added in Code |
| Folder Selection | Implemented in Code |
| ZIP Backup Creation | Implemented in Code |
| Background Backup Processing | Implemented in Code |
| Local Backup Storage | Implemented in Code |
| Backup Desktop Integration | Implemented in Code |
| Backup Desktop Shortcut | Implemented in Code |
| Backup Launcher Integration | Implemented in Code |
| Backup Universal Search Integration | Implemented in Code |
| Backup Runtime Testing | Pending |
| Network Monitor Application Entry | Added in Code |
| Network Monitor Desktop Integration | Added in Code |
| Network Monitor Launcher Integration | Added in Code |
| Network Monitor Universal Search Integration | Added in Code |
| Network Monitor Module Runtime Testing | Pending |
| Backup History Application Entry | Added in Code |
| Backup History Desktop Integration | Added in Code |
| Backup History Launcher Integration | Added in Code |
| Backup History Universal Search Integration | Added in Code |
| Backup History Module Runtime Testing | Pending |
| Expanded Desktop QSS Styling | Implemented in Code |
| Appearance Runtime Testing | Pending |
| Notification Runtime Testing | Pending |
| System Information Runtime Testing | Pending |

## Project Status

Novux is currently in active development. The project has progressed from a basic desktop interface into a desktop environment simulator with multiple built-in applications and system utilities.

The current implementation includes desktop window management, system monitoring, process management, an expanded File Manager, a built-in Terminal, System Settings, appearance customization, a Notification Center, a System Information application, and a System Power Menu.

The Application Launcher provides a dedicated application browsing and launching experience. It includes application cards, search, category filtering, and separate views for all applications, favorites, and recently opened applications. Users can mark applications as favorites and revisit up to eight recently opened applications. These preferences are saved locally in `data/launcher_preferences.json`. The launcher has been expanded to include Network Manager, Calendar and Scheduler, System Cleanup, Backup Manager, Network Monitor, and Backup History alongside the other available applications.

Universal Search introduces a centralized search interface for accessing applications, files, folders, and supported settings categories from the Novux desktop. It can be opened using `Ctrl + Space`, allowing users to search for built-in applications and files or folders in configured Windows user directories. Search results can be selected using the keyboard or mouse. Applications are opened through the desktop window manager, while files and folders are opened through their associated Windows applications. File searching is designed to run in the background to help keep the desktop responsive. The search interface also includes category filters, search suggestions, result counts, and a short delay before starting searches. Network Monitor and Backup History have also been added to its application list. Runtime testing is still required.

Quick Settings provides quick access to system usage information, desktop visibility controls, notification preferences, theme selection, and accent color customization. It uses the shared Settings Manager to store preference changes.

The expanded File Manager introduces additional file management functionality, including creating, renaming, copying, moving, deleting, searching, and viewing properties of files and folders. It also supports persistent folder bookmarks. Its functionality is organized into separate modules to improve project structure and maintainability.

The built-in Terminal adds command-line functionality to the desktop environment by allowing users to execute supported commands and navigate directories without leaving Novux.

The System Settings application introduces centralized configuration management. It provides a dedicated interface for managing general, appearance, desktop, notification, and system preferences. Configuration values are stored locally in JSON format, allowing settings to persist between application sessions.

The Appearance Manager connects appearance preferences to the desktop interface. Users can select themes, accent colors, and wallpaper preferences. These choices are applied through dynamically updated Qt Style Sheets (QSS), with further runtime testing and visual refinement still required.

The Notification System introduces a centralized notification manager and a dedicated Notification Center. The desktop interface includes notification access and an unread notification counter. The existing Notification Manager supports System, Applications, Security, and Updates categories. Security Center uses this system to create a notification when the Microsoft Defender Quick Scan command completes successfully. Further work is required to test notification behavior and connect notification generation to other applications.

The System Information application expands Novux's system utilities by presenting operating system, processor, memory, storage, network, device, and uptime information. It also includes options to refresh the displayed information and copy a system report.

The System Power Menu adds a dedicated power interface accessible from the desktop's top panel. It provides options for simulated locking and sleep behavior, restarting Novux, and shutting down the Novux application. Confirmation dialogs are included for restart and shutdown actions. These features are designed to manage the Novux application and do not directly control Windows power states.

The Desktop Widget Center introduces a separate interface for viewing frequently needed information. It includes a digital clock, date display, CPU usage, RAM usage, storage usage, system information, and system uptime. Resource information is refreshed automatically, with an additional manual refresh option. The module uses the Novux visual style and is awaiting integration into the main desktop interface and runtime testing.

The Storage Analyzer expands Novux's system utilities by providing an overview of available drives and their storage utilization. Users can select folders to scan, view their total size, count files and folders, identify the largest files, and inspect a folder size breakdown. Folder scanning is handled by a background worker to help keep the interface responsive. Runtime testing is still required.

The Startup Manager introduces a read-only way to inspect applications configured to launch with Windows. It reads selected Windows Run registry locations and the current user's and all users' Startup folders. Users can search through the detected entries, inspect their sources and commands, and open the location of Startup Folder entries. It does not modify registry values or disable startup applications. Runtime testing is still required.

The Security Center is a Novux module designed to provide an overview of selected Windows security information. It retrieves Microsoft Defender antivirus and real-time protection status and checks the enabled state of available Windows Firewall profiles using PowerShell. The information is displayed through separate status cards, allowing users to review reported protection settings from within the Novux desktop.

Security Center also provides recommendations when selected protection features are disabled or their status cannot be confirmed. It includes shortcuts to Windows Security, firewall-related security settings, and Windows Update settings. A Microsoft Defender Quick Scan option allows users to request a Quick Scan through PowerShell after confirming the action. When the command completes successfully, Security Center sends a notification through the existing Notification Manager using the Security category.

Security Center is connected to the main desktop application window management system, desktop shortcuts, Application Launcher, and Universal Search. It also has its own QSS styling for its cards, labels, recommendations, and action buttons.

Security Center is an informational interface and does not replace Microsoft Defender or Windows Security. Its Windows Update card currently provides access to Windows Update settings rather than reporting live update status. The firewall shortcut opens Windows security settings rather than a dedicated firewall configuration page. Runtime testing is still required to confirm the accuracy of the retrieved information, the availability of PowerShell commands, and Quick Scan behavior.

The Network Manager introduces a utility for viewing network interface information and system-wide network traffic counters. It uses `psutil` to retrieve network statistics and provides information about transmitted and received data. It is connected to the desktop application management system, Application Launcher, and Universal Search. Its counters should be understood as system-wide information rather than per-application network usage. Runtime testing is still required.

The Calendar and Scheduler introduces a local event management application. It provides functionality for creating, displaying, and removing saved events. Event information is stored locally in JSON format. It is connected to the desktop, Application Launcher, and Universal Search. More advanced features such as reminders, recurring events, and calendar synchronization remain possible future improvements.

The System Cleanup module introduces a utility for scanning temporary files and reviewing potential cleanup candidates. It uses background processing for scanning and includes path checks intended to restrict cleanup operations to the configured temporary directory. Users should review files before deleting them. The module is connected to the desktop, Application Launcher, and Universal Search. Runtime testing is required before relying on its cleanup operations.

The Backup Manager introduces a local backup utility that creates compressed ZIP archives from selected folders. It uses background processing for backup creation and stores generated archives in the project's `backups` directory. It is connected to the desktop, Application Launcher, and Universal Search. The current implementation is intended for basic folder backups and does not yet provide a complete automated backup and recovery system.

The Network Monitor is a newly registered Novux application intended to provide a dedicated interface for monitoring network activity. It is separate from Network Manager and is included in the desktop application registry, Application Launcher, and Universal Search. Its application identifier is `network_monitor`. The separate application module and its live monitoring behavior still require implementation and runtime testing.

The Backup History is a newly registered Novux application intended to complement Backup Manager by providing a dedicated interface for reviewing existing backup archives. It is included in the desktop application registry, Application Launcher, and Universal Search. Its application identifier is `backup_history`. The separate application module and its archive-management behavior still require implementation and runtime testing.

The desktop has been updated to accommodate the expanded application list. Network Monitor and Backup History have been added to the desktop application registry, application title mapping, launch logic, and startup application mapping. The Application Launcher and Universal Search have also been updated to include both applications.

The stylesheet has been expanded with additional styling rules for the Application Launcher, Universal Search, and the newer application modules. These additions follow the existing Novux dark interface, using navy backgrounds, cyan accents, and consistent application controls. Some selectors may require adjustment to match the actual object names used by individual modules.

Novux remains under active development, with further work focused on integrating new desktop features, testing existing modules, improving application interactions, refining the visual design, and expanding the functionality of the desktop environment.

**Runtime testing is still required for the latest Application Launcher, Universal Search, Desktop, new module integrations, and stylesheet changes.**
