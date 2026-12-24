# Novux — Futuristic Desktop Environment

Novux is a Python-based desktop environment designed to simulate a modern, futuristic operating system experience. Built using **Python 3.14 and PySide6**, the project focuses on creating an interactive desktop interface with application windows, system monitoring, process management, file browsing, terminal access, system settings, notifications, system information, application launching, quick settings, power management, desktop widgets, universal search, storage analysis, startup management, security monitoring, network monitoring, calendar scheduling, system cleanup, backup management, system resource alerts, system activity history, and a customizable desktop appearance.

The project is currently under active development. Its modules include the desktop interface, application window management, System Monitor, Process Manager, expanded File Manager, Terminal, System Settings, Appearance Manager, Notification Center, System Information, Application Launcher, Quick Settings, System Power Menu, Universal Search, Storage Analyzer, Startup Manager, Security Center, Network Manager, Network Monitor, Calendar and Scheduler, System Cleanup, Backup Manager, Backup History, Resource Alerts, Notes, Clipboard Manager, Task Manager, Performance History, Activity Manager, and System Activity Center.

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
- **Universal Search Integration** — Connects Universal Search to the main desktop environment.
- **Keyboard Shortcut** — Provides quick access to Universal Search using `Ctrl + Space`.
- **Expanded Application Registration** — Maintains application identifiers and their corresponding application windows.
- **Application Window Reuse** — Activates an existing application window instead of unnecessarily opening duplicate instances.
- **Startup Application Mapping** — Includes supported application identifiers in the desktop startup application mapping.
- **Desktop Application Management** — Routes application selections through the central desktop application-opening system.
- **Resource Alerts Integration** — Connects System Resource Alerts to the desktop, dock, dashboard, and startup application mapping.
- **System Activity Center Integration** — Connects the Activity Center to the desktop, dock, dashboard, and startup application mapping.
- **Application Activity Tracking** — Records application opening and closing events.
- **Notification Activity Integration** — Connects notification events to the Activity Manager.

### Window Management

- **Multiple Application Windows** — Open and manage multiple application windows.
- **Window Movement** — Drag windows around the desktop.
- **Window Resizing** — Adjust application window dimensions.
- **Minimize and Maximize** — Control application window states.
- **Window Closing** — Close individual application windows.
- **Window Reuse** — Selecting an already-open application activates its existing window.
- **Application Window Identification** — Uses application identifiers to recognize and reuse existing application windows.
- **Window Positioning** — Positions newly opened application windows with an offset to help separate overlapping windows.

### Application Launcher

- **Application Launcher Module** — Provides a dedicated application launcher interface.
- **Application Listing** — Organizes available applications into individual application entries.
- **Application Cards** — Displays application icons, names, descriptions, and categories.
- **Application Search** — Filters applications using their names, descriptions, categories, and identifiers.
- **Application Launching** — Opens selected applications through the existing desktop window manager.
- **Application Categories** — Organizes applications into System, Utilities, Personalization, and Productivity categories.
- **Category Filtering** — Filters the application list according to the selected category.
- **Favorites** — Allows users to mark applications as favorites and view them separately.
- **Recently Opened Applications** — Keeps a list of up to eight recently opened applications.
- **Persistent Launcher Preferences** — Saves favorites and recently opened applications in `data/launcher_preferences.json`.
- **Expanded Application Listing** — Includes the newer system, productivity, and utility applications.
- **Centralized Application Launching** — Sends selected application identifiers to the desktop instead of creating application windows independently.
- **Launcher and Desktop Coordination** — Coordinates application selection, launcher closure, and application opening through the desktop integration.

### Universal Search

- **Universal Search Module** — Provides a centralized search interface for accessing applications, files, folders, and settings.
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
- **Search Result Status** — Displays search progress, matching result counts, and messages when no results are found.
- **Desktop Window Integration** — Uses the existing desktop application management system when launching applications from search.
- **Expanded Application Search** — Includes supported applications and utilities, including Network Monitor, Backup History, and Security Center.

*Note: File searching is limited to configured common Windows user directories, including Desktop, Documents, Downloads, Pictures, Videos, and Music. The search worker has a scan limit and a maximum result count.*

### Quick Settings

- **Quick Settings Interface** — Provides a dedicated interface for frequently used desktop preferences.
- **System Overview** — Displays CPU, RAM, and disk usage through live progress indicators.
- **CPU Usage Monitoring** — Displays current processor utilization as a percentage.
- **Memory Usage Monitoring** — Displays current RAM utilization as a percentage.
- **Disk Usage Monitoring** — Displays current disk utilization alongside CPU and RAM usage.
- **Automatic System Updates** — Refreshes CPU, memory, and disk information every two seconds.
- **Manual Refresh** — Allows users to manually refresh system usage information.
- **Desktop Shortcut Controls** — Enable or disable desktop shortcuts.
- **Clock Controls** — Enable or disable the desktop clock.
- **System Status Controls** — Show or hide desktop system status indicators.
- **Notification Controls** — Enable or disable notifications.
- **Theme Selection** — Switch between Dark and Light themes.
- **Accent Color Selection** — Choose between Cyan, Blue, Purple, and Green.
- **Settings Integration** — Uses the shared Settings Manager to save preference changes.
- **Live Desktop Updates** — Applies supported preference changes to the desktop.

### System Power Menu

- **Power Menu Module** — Provides a dedicated interface for managing the Novux desktop session.
- **Lock Screen Option** — Provides a simulated lock screen action.
- **Sleep Mode Option** — Provides a simulated sleep mode action.
- **Restart Novux** — Requests confirmation before restarting the Novux application.
- **Shut Down Novux** — Requests confirmation before closing the Novux application.
- **Action Signals** — Uses signals to communicate selected power actions to the main desktop.
- **Confirmation Dialogs** — Helps prevent accidental restarts and shutdowns.
- **Application-Level Power Management** — Power actions operate on the Novux application rather than shutting down or restarting Windows.

*Note: Lock Screen and Sleep Mode currently display simulated responses. They do not yet lock the Windows session or suspend the computer.*

### System Monitor

- **CPU Usage** — Displays real-time processor usage.
- **RAM Usage** — Displays memory utilization.
- **Disk Usage** — Displays system drive utilization.
- **Hardware Information** — Shows processor details, core counts, total RAM, and system drive capacity.
- **Network Monitoring** — Displays current upload and download speeds and cumulative network traffic totals.
- **Network Speed Calculation** — Uses elapsed-time calculations to determine network transfer rates.
- **Automatic Updates** — Refreshes system statistics every second.
- **Disk Usage Caching** — Uses a five-second cache period for disk information to reduce repeated system queries.
- **Safe System Information Retrieval** — Handles unavailable system information without unnecessarily interrupting other monitoring updates.
- **Timer Management** — Stops the monitoring timer when the application is closed.

*Note: System Monitor displays system-wide network counters and resource information. It does not provide per-application network usage.*

### Performance History

- **Performance History Interface** — Provides a dedicated application for viewing recent system performance information.
- **CPU Usage History** — Displays recorded processor usage over time through a live chart.
- **Memory Usage History** — Displays recorded memory utilization over time.
- **Disk Usage History** — Displays recorded disk utilization over time.
- **Performance Charts** — Uses custom chart widgets to visualize collected system resource readings.
- **Performance Statistics** — Displays minimum, maximum, and average usage values for monitored resources.
- **Automatic Data Collection** — Collects CPU, memory, and disk usage readings every second.
- **Reading History** — Keeps up to 60 recent performance readings in memory.
- **Independent Resource Sampling** — Handles individual resource readings separately so an unavailable disk reading does not unnecessarily prevent CPU and memory history updates.
- **Disk Usage Caching** — Uses a five-second cache period to reduce repeated disk information queries.
- **Pause and Resume** — Allows users to pause and resume performance data collection.
- **Clear History** — Provides an option to clear the currently collected performance readings.
- **Timer Management** — Stops the monitoring timer when the application is closed.
- **Desktop Integration** — Connects Performance History to the desktop application management system.
- **Application Launcher Integration** — Adds Performance History to the Application Launcher.

*Note: Performance History currently stores readings in memory and does not preserve historical data after the application closes.*

### System Resource Alerts

- **Resource Alerts Interface** — Provides a dedicated application for monitoring system resource usage and reviewing warning thresholds.
- **CPU Monitoring** — Tracks processor utilization and compares it against a configurable warning threshold.
- **RAM Monitoring** — Tracks memory utilization and compares it against a configurable warning threshold.
- **Disk Monitoring** — Tracks disk utilization and compares it against a configurable warning threshold.
- **Configurable Thresholds** — Allows users to set CPU, memory, and disk warning percentages.
- **Default Warning Thresholds** — Uses initial thresholds of 85% for CPU, 85% for memory, and 90% for disk usage.
- **Automatic Resource Updates** — Refreshes monitored resource information every two seconds.
- **Resource Status Indicators** — Displays current resource readings and their warning status.
- **Automatic Notifications** — Can generate notifications when monitored resource usage reaches a configured threshold.
- **Notification Toggle** — Provides a control for enabling or disabling automatic resource warning notifications.
- **Notification Cooldown** — Uses a five-minute cooldown for each monitored resource to reduce repeated warning notifications.
- **Notification Manager Integration** — Sends resource warnings through the existing Notification Manager.
- **Settings Integration** — Uses the shared Settings Manager to store resource alert preferences and thresholds.
- **Desktop Integration** — Registers Resource Alerts with the main desktop application management system.
- **Desktop Shortcut and Dock Integration** — Adds direct access to Resource Alerts.
- **Dashboard Access** — Provides access to Resource Alerts from the desktop dashboard.

*Note: Resource Alerts provides threshold-based notifications using the current system readings. Runtime behavior and settings persistence still require testing.*

### Process Manager

- **Running Process List** — Displays currently running system processes.
- **Process Information** — Shows process IDs (PID), names, CPU usage, and memory consumption.
- **Process Search** — Searches for processes using their names or PIDs.
- **Search Optimization** — Prepares lowercase process names during list retrieval to reduce repeated string conversions while filtering.
- **Manual Refresh** — Refreshes the process list when needed.
- **Automatic Refresh** — Updates the process list periodically.
- **Table Update Optimization** — Temporarily disables table updates while rebuilding process rows to reduce unnecessary interface redraws.
- **Process Identity Verification** — Stores process creation information and checks process identity before termination to reduce the risk of acting on a reused PID.
- **Timer Cleanup** — Stops the refresh timer when the application is closed.

### File Manager

- **File and Folder Browsing** — Provides access to files and directories.
- **File Operations** — Supports creating, renaming, copying, moving, and deleting files and folders.
- **File Properties** — Displays information about selected files and folders.
- **File Context Menu** — Provides additional actions through context menus.
- **File Search** — Searches for files and folders.
- **Folder Bookmarks** — Allows users to save frequently accessed folders.
- **Bookmark Persistence** — Stores folder bookmarks locally.
- **File Manager Tools** — Separates file operations, properties, context menus, and search into dedicated modules.

### Terminal

- **Built-in Terminal** — Provides a command-line interface inside Novux.
- **Command Execution** — Allows users to execute supported system commands.
- **Directory Navigation** — Supports navigating between directories.
- **Terminal Integration** — Opens the Terminal through the desktop application management system.

### System Settings

- **Settings Manager** — Provides centralized management of application preferences.
- **Settings Panel** — Organizes available configuration options.
- **General Settings** — Provides access to general application preferences.
- **Appearance Settings** — Manages theme and accent color preferences.
- **Desktop Settings** — Controls supported desktop interface options.
- **Notification Settings** — Manages notification preferences.
- **Startup Application Settings** — Allows users to select the application opened during startup.
- **JSON Settings Storage** — Stores configuration values locally in `data/settings.json`.

### Appearance Manager

- **Theme Customization** — Supports Dark and Light themes.
- **Accent Color Customization** — Supports Cyan, Blue, Purple, and Green accent colors.
- **Wallpaper Preferences** — Provides wallpaper-related appearance preferences.
- **Dynamic QSS Styling** — Applies appearance preferences through Qt Style Sheets.
- **Persistent Preferences** — Reads saved appearance settings from the centralized JSON configuration.
- **Application Styling** — Includes styling for desktop elements, application cards, search interfaces, and newer application modules.

*Note: Wallpaper choices currently use background colors rather than image files. QSS selectors may require adjustment to match the object names used in individual applications.*

### Notification System

- **Notification Manager** — Provides a centralized module for managing desktop notifications.
- **Notification Center** — Provides a dedicated application window for viewing notifications.
- **Notification Access** — Adds a notification entry point to the desktop interface.
- **Unread Notification Count** — Displays an unread notification counter on the desktop.
- **Notification Updates** — Uses signals to notify the desktop when notification data changes.
- **Notification Settings Integration** — Connects notification availability to the notification preference in System Settings.
- **Notification Categories** — Organizes notifications into System, Applications, Security, and Updates categories.
- **Security Notifications** — Allows Security Center to send notifications through the existing Notification Manager.
- **Resource Warning Notifications** — Allows System Resource Alerts to send CPU, memory, and disk usage warnings.
- **Activity Manager Connection** — Sends newly created notification information to the Activity Manager for activity history recording.

### System Activity Center

- **Activity Center Interface** — Provides a dedicated application for reviewing recent Novux activity.
- **Activity Manager** — Records, retrieves, filters, and manages activity history.
- **Application Activity Tracking** — Records when built-in Novux applications are opened and closed.
- **Notification Activity Tracking** — Records notification events received through the Notification Manager.
- **Activity Categories** — Organizes recorded events into supported categories.
- **Activity Search** — Allows users to search recorded activities.
- **Category Filtering** — Filters activity history according to the selected category.
- **Activity Details** — Allows users to view additional information about a selected activity.
- **Remove Selected Activity** — Provides an option to remove an individual activity entry.
- **Clear Activity History** — Allows users to clear the stored activity history.
- **Automatic Activity Updates** — Uses signals to update the Activity Center when new activities are recorded.
- **Local JSON Storage** — Stores activity history in `data/activity_history.json`.
- **Activity History Limit** — Keeps a maximum of 300 activity entries.
- **Desktop Integration** — Connects System Activity Center to the desktop, dock, dashboard, and startup application mapping.

*Note: System Activity Center currently records application opening and closing events and notification activity. It is not yet a complete log of every Windows or Novux system event.*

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

*Note: Desktop Widget Center has been added as a module. Desktop integration and runtime testing remain pending.*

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
- **Optimized Largest File Tracking** — Uses a min-heap to retain only the 15 largest files during scanning.
- **Folder Size Breakdown** — Organizes storage usage by the first-level folders inside the selected directory.
- **Scan Progress Updates** — Emits progress information periodically, including updates after every 500 files.
- **Scan Interruption Support** — Checks for a thread interruption request during traversal.
- **Symbolic Link Handling** — Skips symbolic-link files and directories.
- **Scan Error Handling** — Skips inaccessible files and directories rather than allowing an individual access error to stop the entire scan.
- **Desktop Integration** — Opens Storage Analyzer through the desktop application management system.

*Note: The scan worker supports interruption checks, but direct user cancellation through the Storage Analyzer interface still requires runtime verification.*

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
- **Desktop Integration** — Opens Startup Manager through the desktop application management system.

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

*Note: Security Center is an informational interface and does not replace Microsoft Defender or Windows Security. Windows Update currently opens the Windows Update settings page rather than retrieving live update status. Firewall Settings currently opens Windows security settings rather than a separate firewall configuration page.*

### Network Manager

- **Network Manager Interface** — Provides a dedicated application for viewing network interface information.
- **Network Information** — Displays available network interface information.
- **Network Traffic Monitoring** — Uses `psutil` network counters to retrieve transmitted and received data.
- **Upload and Download Information** — Provides information about network data transmission and reception.
- **Traffic Counters** — Displays cumulative network traffic information.
- **Desktop Integration** — Connects Network Manager to the desktop application window management system.
- **Application Launcher Entry** — Adds Network Manager to the Application Launcher under the System category.
- **Universal Search Entry** — Adds Network Manager to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to Network Manager from the desktop.

*Note: Network traffic counters are system-wide cumulative counters rather than per-application or per-session usage.*

### Network Monitor

- **Network Monitor Interface** — Provides a dedicated application for monitoring current network activity.
- **Upload Rate** — Displays the current system-wide upload rate.
- **Download Rate** — Displays the current system-wide download rate.
- **Total Data Sent** — Displays the cumulative amount of data transmitted.
- **Total Data Received** — Displays the cumulative amount of data received.
- **Network Interface Listing** — Displays available network interfaces and their reported activity.
- **Interface Information** — Shows interface status and sent and received data.
- **Automatic Refresh** — Uses a `QTimer` to refresh network statistics automatically.
- **Manual Refresh** — Allows users to manually update displayed network information.
- **Error Handling** — Displays an error status if network information cannot be retrieved.
- **Desktop Integration** — Connects Network Monitor to the desktop application management system.
- **Application Launcher Integration** — Adds Network Monitor to the Application Launcher under the System category.
- **Universal Search Integration** — Makes Network Monitor searchable through Universal Search.
- **QSS Styling** — Includes dedicated stylesheet rules for the Network Monitor interface.

*Note: Network Monitor uses system-wide network counters provided by `psutil`. It does not identify network usage by individual applications.*

### Calendar and Scheduler

- **Calendar and Scheduler Interface** — Provides a dedicated application for organizing scheduled events.
- **Event Management** — Supports creating and managing calendar events.
- **Local Event Storage** — Stores event information using a local JSON data file.
- **Event Listing** — Displays saved events in the application interface.
- **Event Removal** — Provides functionality for removing saved events.
- **Desktop Integration** — Connects Calendar and Scheduler to the desktop application management system.
- **Application Launcher Entry** — Adds Calendar and Scheduler to the Application Launcher under the Productivity category.
- **Universal Search Entry** — Adds Calendar and Scheduler to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to Calendar and Scheduler from the desktop.

*Note: Automatic reminders, recurring events, and advanced calendar synchronization are not yet established features.*

### System Cleanup

- **System Cleanup Interface** — Provides a dedicated utility for reviewing temporary files.
- **Temporary File Scanning** — Scans the configured temporary directory for cleanup candidates.
- **Background Scanning** — Uses a worker thread to perform file scanning outside the main interface.
- **Cleanup Candidate Information** — Provides information about files identified during scanning.
- **File Count and Size Information** — Helps users review the temporary files found during a scan.
- **Safe Deletion Checks** — Uses resolved-path checks to help restrict deletion operations to the configured temporary directory.
- **Inaccessible File Handling** — Handles file and directory access problems during scanning.
- **Desktop Integration** — Connects System Cleanup to the desktop application management system.
- **Application Launcher Entry** — Adds System Cleanup to the Application Launcher under the Utilities category.
- **Universal Search Entry** — Adds System Cleanup to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to System Cleanup from the desktop.

*Note: System Cleanup is designed around temporary-file inspection. Users should review cleanup candidates before removing files. It should not be treated as a complete Windows disk-cleanup replacement.*

### Backup Manager

- **Backup Manager Interface** — Provides a dedicated application for creating local backups.
- **Folder Selection** — Allows users to select a folder as the backup source.
- **ZIP Backup Creation** — Creates compressed ZIP archive backups of selected folders.
- **Local Backup Storage** — Stores created backups in the project's `backups` directory.
- **Background Backup Processing** — Uses a worker thread to perform backup operations outside the main interface.
- **Backup Progress Information** — Provides status information during backup creation.
- **File Handling** — Skips symbolic-link files during backup processing.
- **Destination Exclusion** — Avoids including the backup destination directory in the source scan when applicable.
- **Error Handling** — Handles file-access and backup-processing errors.
- **Desktop Integration** — Connects Backup Manager to the desktop application management system.
- **Application Launcher Entry** — Adds Backup Manager to the Application Launcher under the Utilities category.
- **Universal Search Entry** — Adds Backup Manager to the Universal Search application list.
- **Desktop Shortcut** — Provides direct access to Backup Manager from the desktop.

*Note: Backup Manager currently creates ZIP archives from selected folders. It should not be treated as a complete automated backup or recovery system. Users should verify that created archives contain the files they expect.*

### Backup History

- **Backup History Interface** — Provides a dedicated application for viewing previously created backup archives.
- **Backup Directory Scanning** — Searches the project's `backups` directory for ZIP archives.
- **Archive Listing** — Displays available backup archives in a list.
- **Archive Information** — Shows archive names, file sizes, and modification dates.
- **Archive Content Inspection** — Allows users to inspect the files and folders contained in a selected ZIP archive.
- **Archive Integrity Verification** — Checks whether a selected ZIP archive can be read without reporting a ZIP integrity error.
- **Archive Entry Information** — Displays information about the contents of selected backup archives.
- **Manual Refresh** — Refreshes the displayed backup archive list.
- **Open Backup Folder** — Provides a shortcut to open the local backups directory through Windows.
- **Delete Backup** — Allows users to delete a selected backup archive after confirmation.
- **Deletion Path Validation** — Uses resolved-path checks to restrict removal to files inside the configured backup directory.
- **Desktop Integration** — Connects Backup History to the desktop application management system.
- **Application Launcher Integration** — Adds Backup History to the Application Launcher under the Utilities category.
- **Universal Search Integration** — Makes Backup History searchable through Universal Search.
- **QSS Styling** — Includes dedicated stylesheet rules for the Backup History interface.

*Note: Backup History currently provides archive listing, inspection, integrity checking, and deletion. It does not restore files or extract backups.*

### Notes

- **Notes Interface** — Provides a dedicated application for creating and managing text notes.
- **Local Storage** — Saves note information in `data/notes.json`.
- **Note Creation** — Allows users to create new notes.
- **Note Editing** — Allows users to update saved note titles and content.
- **Note Deletion** — Provides functionality for deleting selected notes.
- **Note Search** — Helps users find saved notes.
- **Timestamps** — Stores note creation and modification information.

### Clipboard Manager

- **Clipboard History** — Keeps a local history of copied text.
- **Text Capture** — Captures text copied while clipboard monitoring is active.
- **Capture Controls** — Provides Pause and Resume Capture controls.
- **Search** — Filters saved clipboard entries.
- **Copy Entry** — Allows users to copy a saved entry back to the clipboard.
- **Delete Entry** — Allows users to remove individual entries.
- **Clear History** — Provides an option to clear saved clipboard history.
- **Duplicate Handling** — Avoids repeatedly saving consecutive identical entries.
- **Local Persistence** — Stores clipboard history in `data/clipboard_history.json`.
- **History Limit** — Limits stored history to a maximum of 100 entries.

*Note: Clipboard Manager stores text entries only. Clipboard monitoring is active while the application is open and capture is enabled. Users should avoid copying passwords or other sensitive information while capture is active.*

### Task Manager

- **Task Management Interface** — Provides a dedicated application for organizing personal tasks.
- **Task Creation** — Allows users to create tasks with titles and descriptions.
- **Task Editing** — Allows users to update existing tasks.
- **Task Deletion** — Allows users to remove tasks.
- **Priority Levels** — Supports task priority settings.
- **Due Dates** — Allows users to assign due dates.
- **Completion Tracking** — Separates completed and pending tasks.
- **Task Filtering** — Provides filters for organizing displayed tasks.
- **Search** — Allows users to search saved tasks.
- **Task Statistics** — Displays task-related summary information.
- **Local Persistence** — Stores task data in `data/tasks.json`.

## Technologies Used

- **Python 3.14** — Main programming language.
- **PySide6** — Desktop application framework.
- **Qt Style Sheets (QSS)** — Interface styling and customization.
- **psutil** — System monitoring, process management, network counters, disk information, and resource usage alerts.
- **QThread** — Background file searching, storage scanning, cleanup scanning, and backup processing.
- **heapq** — Maintains the largest-file list efficiently during Storage Analyzer scans.
- **time and process metadata** — Supports elapsed-time calculations and process identity checks where required.
- **QTimer** — Periodic updates for system and network information, performance history, and resource monitoring.
- **QObject Signals** — Communicates activity changes between application modules.
- **PowerShell** — Retrieves selected Microsoft Defender and Windows Firewall information and requests Defender Quick Scans.
- **Windows Security URI Protocols** — Opens supported Windows security settings.
- **Windows Registry (`winreg`)** — Read-only inspection of startup entries.
- **JSON** — Local settings, launcher preferences, notes, clipboard history, tasks, calendar events, activity history, and other application data storage.
- **ZIP Archives (`zipfile`)** — Used by Backup Manager to create and Backup History to inspect local compressed backups.
- **os and pathlib** — File-system and directory operations.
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
│   ├── performance_history.py
│   ├── resource_alerts.py
│   ├── activity_manager.py
│   ├── activity_center.py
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
│   ├── activity_history.json
│   └── application data files
├── backups/
├── requirements.txt
└── README.md
```

*The project structure above represents the main modules and directories. Some filenames and folders may differ depending on the current project version. The `data/` directory and its JSON files are generated automatically by the relevant Novux managers when they initialize and save application data. The `backups/` directory is used by Backup Manager to store local ZIP archives and by Backup History to inspect and manage those archives.*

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
| Desktop Application Registration | Updated in Code |
| Desktop Application Identifier Mapping | Updated in Code |
| Desktop Startup Application Mapping | Updated in Code |
| Desktop Application Window Reuse | Implemented in Code |
| Application Launcher Module | Implemented |
| Application Launcher Search | Implemented in Code |
| Application Launcher Cards | Implemented in Code |
| Application Launcher Favorites | Implemented in Code |
| Application Launcher Recent Applications | Implemented in Code |
| Application Launcher Category Filtering | Implemented in Code |
| Application Launcher Desktop Integration | Integrated in Code |
| Application Launcher Runtime Testing | Pending |
| Universal Search Module | Implemented in Code |
| Universal Search Application Search | Implemented in Code |
| Universal Search File and Folder Search | Implemented in Code |
| Universal Search Settings Search | Implemented in Code |
| Universal Search Keyboard Shortcut | Implemented in Code |
| Universal Search Desktop Integration | Implemented in Code |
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
| System Monitor | Implemented |
| System Monitor Network Speed Calculation | Implemented in Code |
| System Monitor Cumulative Network Totals | Implemented in Code |
| System Monitor Disk Usage Caching | Implemented in Code |
| System Monitor Safe Information Retrieval | Implemented in Code |
| System Monitor Timer Cleanup | Implemented in Code |
| System Monitor Runtime Testing | Pending |
| Performance History Module | Added in Code |
| Performance History Charts | Implemented in Code |
| Performance Minimum, Maximum, and Average Statistics | Implemented in Code |
| Automatic Performance Data Collection | Implemented in Code |
| Performance History Pause and Resume | Implemented in Code |
| Performance History Clear Function | Implemented in Code |
| Performance History Independent Resource Sampling | Implemented in Code |
| Performance History Disk Usage Caching | Implemented in Code |
| Performance History Timer Cleanup | Implemented in Code |
| Performance History Desktop Integration | Implemented in Code |
| Performance History Launcher Integration | Implemented in Code |
| Performance History Runtime Testing | Pending |
| System Resource Alerts Module | Added in Code |
| Resource Alerts CPU Monitoring | Implemented in Code |
| Resource Alerts RAM Monitoring | Implemented in Code |
| Resource Alerts Disk Monitoring | Implemented in Code |
| Resource Alerts Configurable Thresholds | Implemented in Code |
| Resource Alerts Automatic Refresh | Implemented in Code |
| Resource Alerts Notification Toggle | Implemented in Code |
| Resource Alerts Notification Cooldown | Implemented in Code |
| Resource Alerts Notification Manager Integration | Implemented in Code |
| Resource Alerts Settings Integration | Implemented in Code |
| Resource Alerts Desktop Integration | Implemented in Code |
| Resource Alerts Runtime Testing | Pending |
| Process Manager | Implemented |
| Process Manager Search Filtering Optimization | Implemented in Code |
| Process Manager Table Update Optimization | Implemented in Code |
| Process Manager Process Identity Verification | Implemented in Code |
| Process Manager Timer Cleanup | Implemented in Code |
| Process Manager Optimization Runtime Testing | Pending |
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
| Appearance Manager | Initial Implementation |
| Theme Customization | Implemented in Code |
| Accent Color Customization | Implemented in Code |
| Wallpaper Preferences | Implemented in Code |
| Dynamic QSS Styling | Implemented in Code |
| Notification Manager | Initial Implementation |
| Notification Center | Initial Implementation |
| Notification Counter Integration | Implemented in Code |
| Notification Settings Integration | Implemented in Code |
| Security Notification Category | Supported |
| Security Center Notification Integration | Implemented in Code |
| Resource Alerts Notification Integration | Implemented in Code |
| Notification Activity Integration | Implemented in Code |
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
| Storage Analyzer Largest File Tracking Optimization | Implemented in Code |
| Storage Analyzer Periodic Scan Progress | Implemented in Code |
| Storage Analyzer Scan Interruption Support | Implemented in Code |
| Storage Analyzer Symbolic Link Handling | Implemented in Code |
| Storage Analyzer Scan Error Handling | Implemented in Code |
| Storage Analyzer Runtime Testing | Pending |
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
| Network Manager Launcher Integration | Implemented in Code |
| Network Manager Universal Search Integration | Implemented in Code |
| Network Manager Runtime Testing | Pending |
| Network Monitor Module | Added in Code |
| Network Monitor Upload and Download Rates | Implemented in Code |
| Network Monitor Cumulative Traffic Totals | Implemented in Code |
| Network Monitor Interface Listing | Implemented in Code |
| Network Monitor Automatic Refresh | Implemented in Code |
| Network Monitor Manual Refresh | Implemented in Code |
| Network Monitor Desktop Integration | Implemented in Code |
| Network Monitor Launcher Integration | Implemented in Code |
| Network Monitor Universal Search Integration | Implemented in Code |
| Network Monitor QSS Styling | Implemented in Code |
| Network Monitor Runtime Testing | Pending |
| Calendar and Scheduler Module | Added in Code |
| Calendar Event Storage | Implemented in Code |
| Calendar Event Listing | Implemented in Code |
| Calendar Event Removal | Implemented in Code |
| Calendar Desktop Integration | Implemented in Code |
| Calendar Launcher Integration | Implemented in Code |
| Calendar Universal Search Integration | Implemented in Code |
| Calendar Runtime Testing | Pending |
| System Cleanup Module | Added in Code |
| Temporary File Scanning | Implemented in Code |
| Background Cleanup Scanning | Implemented in Code |
| Cleanup Candidate Review | Implemented in Code |
| Cleanup Path Checks | Implemented in Code |
| Cleanup Desktop Integration | Implemented in Code |
| Cleanup Launcher Integration | Implemented in Code |
| Cleanup Universal Search Integration | Implemented in Code |
| Cleanup Runtime Testing | Pending |
| Backup Manager Module | Added in Code |
| Folder Selection | Implemented in Code |
| ZIP Backup Creation | Implemented in Code |
| Background Backup Processing | Implemented in Code |
| Local Backup Storage | Implemented in Code |
| Backup Desktop Integration | Implemented in Code |
| Backup Launcher Integration | Implemented in Code |
| Backup Universal Search Integration | Implemented in Code |
| Backup Runtime Testing | Pending |
| Backup History Module | Added in Code |
| Backup History Archive Integrity Verification | Implemented in Code |
| Backup History Archive Entry Information | Implemented in Code |
| Backup History Deletion Path Validation | Implemented in Code |
| Backup History Runtime Testing | Pending |
| Backup ZIP Archive Detection | Implemented in Code |
| Backup Archive Information | Implemented in Code |
| Backup Archive Content Inspection | Implemented in Code |
| Backup History Manual Refresh | Implemented in Code |
| Open Backup Directory | Implemented in Code |
| Confirmed Backup Archive Deletion | Implemented in Code |
| Backup Directory Deletion Path Validation | Implemented in Code |
| Backup History Desktop Integration | Implemented in Code |
| Backup History Launcher Integration | Implemented in Code |
| Backup History Universal Search Integration | Implemented in Code |
| Backup History QSS Styling | Implemented in Code |
| Backup History Runtime Testing | Pending |
| Notes Module | Implemented in Code |
| Notes Local JSON Storage | Implemented in Code |
| Clipboard Manager | Implemented in Code |
| Clipboard History Persistence | Implemented in Code |
| Task Manager | Implemented in Code |
| Task Local JSON Storage | Implemented in Code |
| Activity Manager Module | Added in Code |
| Activity History Recording | Implemented in Code |
| Application Open and Close Tracking | Implemented in Code |
| Notification Activity Integration | Implemented in Code |
| Activity Category Management | Implemented in Code |
| Activity Search and Filtering | Implemented in Code |
| Activity Details Display | Implemented in Code |
| Activity Removal | Implemented in Code |
| Activity History Clearing | Implemented in Code |
| Activity JSON Persistence | Implemented in Code |
| Activity History Limit | Implemented in Code |
| System Activity Center Interface | Added in Code |
| Activity Center Desktop Integration | Implemented in Code |
| Activity Center Desktop Shortcut | Implemented in Code |
| Activity Center Dock Integration | Implemented in Code |
| Activity Center Dashboard Access | Implemented in Code |
| Activity Center Startup Application Mapping | Implemented in Code |
| Activity Center Runtime Testing | Pending |
| Expanded Desktop QSS Styling | Implemented in Code |
| Appearance Runtime Testing | Pending |
| Notification Runtime Testing | Pending |
| System Information Runtime Testing | Pending |

## Project Status

Novux is currently in active development. The project has progressed from a basic desktop interface into a desktop environment simulator with multiple built-in applications and system utilities.

The current implementation includes desktop window management, system monitoring, process management, an expanded File Manager, a built-in Terminal, System Settings, appearance customization, a Notification Center, a System Information application, and a System Power Menu. Recent performance-focused changes also optimize Storage Analyzer largest-file tracking and scan traversal, improve Process Manager filtering, table refresh behavior, process identity checks, and timer cleanup, and improve System Monitor and Performance History resource sampling and disk usage caching. These changes are implemented in code and still require runtime testing.

The Application Launcher provides a dedicated application browsing and launching experience. It includes application cards, search, category filtering, and separate views for all applications, favorites, and recently opened applications. Users can mark applications as favorites and revisit up to eight recently opened applications. These preferences are saved locally in `data/launcher_preferences.json`.

Universal Search introduces a centralized search interface for accessing applications, files, folders, and supported settings categories from the Novux desktop. It can be opened using `Ctrl + Space`, allowing users to search for built-in applications and files or folders in configured Windows user directories. Search results can be selected using the keyboard or mouse. Applications are opened through the desktop window manager, while files and folders are opened through their associated Windows applications. File searching is designed to run in the background to help keep the desktop responsive. The search interface also includes category filters, search suggestions, result counts, and a short delay before starting searches.

Quick Settings provides quick access to system usage information, desktop visibility controls, notification preferences, theme selection, and accent color customization. It uses the shared Settings Manager to store preference changes.

The expanded File Manager introduces additional file management functionality, including creating, renaming, copying, moving, deleting, searching, and viewing properties of files and folders. It also supports persistent folder bookmarks. Its functionality is organized into separate modules to improve project structure and maintainability.

The built-in Terminal adds command-line functionality to the desktop environment by allowing users to execute supported commands and navigate directories without leaving Novux.

The System Settings application introduces centralized configuration management. It provides a dedicated interface for managing general, appearance, desktop, notification, and system preferences. Configuration values are stored locally in JSON format, allowing settings to persist between application sessions.

The Appearance Manager connects appearance preferences to the desktop interface. Users can select themes, accent colors, and wallpaper preferences. These choices are applied through dynamically updated Qt Style Sheets (QSS), with further runtime testing and visual refinement still required.

The Notification System introduces a centralized notification manager and a dedicated Notification Center. The desktop interface includes notification access and an unread notification counter. The existing Notification Manager supports System, Applications, Security, and Updates categories. Security Center uses this system to create a notification when the Microsoft Defender Quick Scan command completes successfully. System Resource Alerts also uses the existing Notification Manager to report CPU, memory, and disk usage warnings through the System category. The Notification Manager is additionally connected to the Activity Manager, allowing notification events to be recorded in the activity history.

The System Activity Center introduces a centralized activity history system for Novux. It uses a separate Activity Manager to record and manage application and notification events. Application opening and closing events are recorded through the desktop application management system, while notification events are connected through the existing Notification Manager.

The Activity Center provides a dedicated interface for reviewing recorded events. Users can search activity history, filter entries by category, inspect individual activity details, remove selected entries, and clear the complete history. Activity information is stored locally in `data/activity_history.json`, with a maximum history limit of 300 entries.

System Activity Center is integrated into the main desktop environment through its application registration, desktop shortcut, dock shortcut, dashboard access, and startup application mapping. The current implementation focuses on Novux application and notification activity. Recording every system event, including all Windows events and additional resource monitoring events, remains outside the current implementation.

The System Information application expands Novux's system utilities by presenting operating system, processor, memory, storage, network, device, and uptime information. It also includes options to refresh the displayed information and copy a system report.

The System Power Menu adds a dedicated power interface accessible from the desktop's top panel. It provides options for simulated locking and sleep behavior, restarting Novux, and shutting down the Novux application. Confirmation dialogs are included for restart and shutdown actions. These features are designed to manage the Novux application and do not directly control Windows power states.

The Desktop Widget Center introduces a separate interface for viewing frequently needed information. It includes a digital clock, date display, CPU usage, RAM usage, storage usage, system information, and system uptime. Resource information is refreshed automatically, with an additional manual refresh option. Desktop integration and runtime testing remain pending.

Performance History expands the system monitoring capabilities of Novux by providing a visual record of recent CPU, memory, and disk usage. It collects resource readings every second and displays them through performance charts. The application also calculates minimum, maximum, and average usage statistics for the collected readings. Disk usage is cached briefly to reduce repeated system queries, and resource sampling is handled independently so a disk-reading problem does not unnecessarily prevent CPU and memory history from updating. Users can pause or resume monitoring and clear the current history. The module currently keeps up to 60 readings in memory and does not save historical data between application sessions.

System Resource Alerts adds a dedicated utility for monitoring CPU, RAM, and disk utilization against configurable warning thresholds. The initial thresholds are set to 85% for CPU usage, 85% for memory usage, and 90% for disk usage. The application refreshes resource information every two seconds and can generate automatic notifications when monitored resources reach their configured thresholds. Users can enable or disable automatic notifications, and a per-resource five-minute cooldown helps reduce repeated alerts. Threshold preferences are stored through the shared Settings Manager, while warning notifications are sent through the existing Notification Manager.

The Storage Analyzer expands Novux's system utilities by providing an overview of available drives and their storage utilization. Users can select folders to scan, view their total size, count files and folders, identify the largest files, and inspect a folder size breakdown. Folder scanning is handled by a background worker to help keep the interface responsive. The storage scan worker has been optimized to keep only the 15 largest files using a min-heap, report progress periodically, skip symbolic links and inaccessible paths, and check for interruption requests during traversal. Runtime testing is still required to verify scan behavior and worker lifecycle handling.

The Startup Manager introduces a read-only way to inspect applications configured to launch with Windows. It reads selected Windows Run registry locations and the current user's and all users' Startup folders. Users can search through the detected entries, inspect their sources and commands, and open the location of Startup Folder entries. It does not modify registry values or disable startup applications.

The Security Center is a Novux module designed to provide an overview of selected Windows security information. It retrieves Microsoft Defender antivirus and real-time protection status and checks the enabled state of available Windows Firewall profiles using PowerShell. The information is displayed through separate status cards, allowing users to review reported protection settings from within the Novux desktop.

Security Center also provides recommendations when selected protection features are disabled or their status cannot be confirmed. It includes shortcuts to Windows Security, firewall-related security settings, and Windows Update settings. A Microsoft Defender Quick Scan option allows users to request a Quick Scan through PowerShell after confirming the action. When the command completes successfully, Security Center sends a notification through the existing Notification Manager using the Security category.

Security Center is connected to the main desktop application window management system, desktop shortcuts, Application Launcher, and Universal Search. It also has its own QSS styling for its cards, labels, recommendations, and action buttons.

Security Center is an informational interface and does not replace Microsoft Defender or Windows Security. Its Windows Update card currently provides access to Windows Update settings rather than reporting live update status. The firewall shortcut opens Windows security settings rather than a dedicated firewall configuration page.

The Network Manager introduces a utility for viewing network interface information and system-wide network traffic counters. It uses `psutil` to retrieve network statistics and provides information about transmitted and received data. It is connected to the desktop application management system, Application Launcher, and Universal Search. Its counters should be understood as system-wide information rather than per-application network usage.

The Network Monitor expands the networking tools available in Novux. It displays current system-wide upload and download rates, cumulative sent and received data, and information about available network interfaces. It uses `psutil` network counters and a timer to refresh the displayed information automatically. A manual refresh control is also available. Network Monitor is connected to the desktop, Application Launcher, and Universal Search, and includes dedicated QSS styling. It does not provide per-application network usage.

The Calendar and Scheduler introduces a local event management application. It provides functionality for creating, displaying, and removing saved events. Event information is stored locally in JSON format. It is connected to the desktop, Application Launcher, and Universal Search. More advanced features such as reminders, recurring events, and calendar synchronization remain possible future improvements.

The System Cleanup module introduces a utility for scanning temporary files and reviewing potential cleanup candidates. It uses background processing for scanning and includes path checks intended to restrict cleanup operations to the configured temporary directory. Users should review files before deleting them. The module is connected to the desktop, Application Launcher, and Universal Search.

The Backup Manager introduces a local backup utility that creates compressed ZIP archives from selected folders. It uses background processing for backup creation and stores generated archives in the project's `backups` directory. It skips symbolic links and includes handling intended to avoid scanning the backup destination as part of the source. It is connected to the desktop, Application Launcher, and Universal Search. The current implementation is intended for basic folder backups and does not yet provide a complete automated backup and recovery system.

Backup History complements Backup Manager by providing a separate interface for reviewing existing ZIP archives in the local `backups` directory. It displays archive names, sizes, and modification dates, and allows users to inspect archive contents and verify ZIP integrity. Users can refresh the archive list, open the backup directory, and delete selected archives after confirmation. The deletion operation uses resolved-path checks to help restrict removal to the configured backup directory. Backup History is connected to the desktop, Application Launcher, and Universal Search and includes dedicated QSS styling. It currently does not restore or extract backups.

Novux also includes productivity applications such as Notes, Clipboard Manager, and Task Manager. Notes provides local note creation, editing, searching, and deletion with JSON persistence. Clipboard Manager maintains a limited local history of copied text and provides capture controls and entry management. Task Manager supports task creation, editing, deletion, priority levels, due dates, completion tracking, filtering, and search. These applications use local data files to preserve their information between sessions.

The desktop has been updated to accommodate the expanded application list. The latest desktop changes update application registration, application identifiers, startup application mapping, and integration with the desktop window management system. Existing application windows can be reused through their identifiers, and selected applications are opened through the centralized desktop application-opening mechanism.

The latest desktop update integrates System Resource Alerts and System Activity Center. Resource Alerts uses the existing Settings Manager and Notification Manager rather than introducing separate settings and notification systems. Activity Center initializes the Activity Manager and connects notification events from the Notification Manager to the activity recording system. Application opening and closing events are recorded through the desktop application management system.

The Application Launcher and Universal Search have been updated to coordinate with the desktop's expanded application list. Their application entries and categories provide access to the available System, Utilities, Personalization, and Productivity applications. Application selections are passed to the desktop using their corresponding identifiers, allowing the desktop to handle application creation and window management.

The stylesheet has been expanded with additional styling rules for the Application Launcher, Universal Search, and newer application modules. These additions follow the existing Novux dark interface, using navy backgrounds, cyan accents, and consistent application controls. Some selectors may require adjustment to match the actual object names used by individual modules.

Novux remains under active development, with further work focused on integrating new desktop features, testing existing modules, improving application interactions, refining the visual design, and expanding the functionality of the desktop environment.

**Runtime testing is still required for the latest System Monitor, Performance History, System Resource Alerts, Storage Analyzer, Backup History, System Activity Center, Network Monitor, System Cleanup, Backup Manager, Security Center, Application Launcher, Universal Search, Desktop, and new module stylesheet changes.**
