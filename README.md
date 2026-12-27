# Novux — Futuristic Desktop Environment

Novux is a Python-based desktop environment designed to simulate a modern, futuristic operating system experience. Built using **Python 3.14, PySide6, and Java 25**, the project focuses on creating an interactive desktop interface with application windows, system monitoring, process management, file browsing, terminal access, system settings, notifications, system information, application launching, quick settings, power management, desktop widgets, universal search, storage analysis, startup management, security monitoring, network monitoring, calendar scheduling, system cleanup, backup management, system resource alerts, system activity history, system diagnostics, and a Java-powered backend engine.

The project follows a **hybrid Python and Java architecture**. Python and PySide6 handle the desktop interface and existing applications, while Java 25 and Maven provide the foundation for backend services and future system-level functionality. The two environments communicate through a JSON Lines protocol using a managed Java process.

The project is currently under active development. Its modules include the desktop interface, application window management, System Monitor, Process Manager, expanded File Manager, Terminal, System Settings, Appearance Manager, Notification Center, System Information, Application Launcher, Quick Settings, System Power Menu, Universal Search, Storage Analyzer, Startup Manager, Security Center, Network Manager, Network Monitor, Calendar and Scheduler, System Cleanup, Backup Manager, Backup History, Resource Alerts, Notes, Clipboard Manager, Task Manager, Performance History, Activity Manager, System Activity Center, System Diagnostics Center, and Java Engine.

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
- **Storage Analyzer Integration** — Adds Storage Analyzer to the desktop application management system.
- **Startup Manager Integration** — Adds Startup Manager to the desktop application management system.
- **Security Center Integration** — Adds Security Center to the desktop application management system.
- **Network Manager Integration** — Connects Network Manager to the desktop application management system.
- **Network Monitor Integration** — Connects Network Monitor to the desktop application management system.
- **Calendar and Scheduler Integration** — Connects Calendar and Scheduler to the desktop application management system.
- **System Cleanup Integration** — Connects System Cleanup to the desktop application management system.
- **Backup Manager Integration** — Connects Backup Manager to the desktop application management system.
- **Backup History Integration** — Connects Backup History to the desktop application management system.
- **Performance History Integration** — Connects Performance History to the desktop application management system.
- **Resource Alerts Integration** — Connects System Resource Alerts to the desktop application management system.
- **Resource Alerts Desktop Shortcut** — Adds direct access to System Resource Alerts from the desktop.
- **Resource Alerts Dock Shortcut** — Adds System Resource Alerts to the application dock.
- **Resource Alerts Dashboard Access** — Provides access to System Resource Alerts through the desktop dashboard.
- **Resource Alerts Startup Mapping** — Registers the Resource Alerts application identifier in the desktop startup application mapping.
- **System Activity Center Integration** — Connects System Activity Center to the main desktop application management system.
- **Activity Center Desktop Shortcut** — Adds direct access to System Activity Center from the desktop.
- **Activity Center Dock Shortcut** — Adds System Activity Center to the application dock.
- **Activity Center Dashboard Access** — Provides access to System Activity Center through the desktop dashboard.
- **Activity Center Startup Mapping** — Registers the Activity Center application identifier in the desktop startup application mapping.
- **System Diagnostics Center Integration** — Registers System Diagnostics Center with the main desktop application management system.
- **Diagnostics Desktop Shortcut** — Adds direct access to System Diagnostics Center from the desktop.
- **Diagnostics Dock Shortcut** — Adds System Diagnostics Center to the application dock.
- **Diagnostics Dashboard Access** — Provides access to System Diagnostics Center through the desktop dashboard quick-access area.
- **Diagnostics Startup Mapping** — Registers the `system_diagnostics` application identifier in the desktop startup application mapping.
- **Java Engine Integration** — Connects the Java backend engine to the main desktop environment.
- **Java Engine Status Indicator** — Displays the Java engine connection and health status in the desktop top panel.
- **Java Engine Startup Management** — Starts the Java backend automatically when the Novux desktop launches.
- **Java Engine Shutdown Management** — Stops the Java process when the Novux desktop closes.
- **Java Engine Health Monitoring** — Sends periodic health-check requests to verify backend availability.
- **Java System Information Integration** — Connects the Java backend's system information command to the existing System Information application.
- **Application Activity Tracking** — Records application opening and closing events through the desktop application management system.
- **Notification Activity Integration** — Connects the Notification Manager to the Activity Manager so notification events can be recorded in the activity history.
- **Expanded Application Registration** — Maintains application identifiers and their corresponding application windows for the expanded collection of built-in applications.
- **Application Window Reuse** — Uses application identifiers to locate and activate existing application windows instead of unnecessarily opening duplicate instances.
- **Startup Application Mapping** — Includes supported application identifiers in the desktop startup application mapping.
- **Expanded Application Access** — Adds access to additional utilities through desktop shortcuts and the Application Launcher.
- **Desktop Application Management** — Routes application selections through the central desktop application-opening system.

### Window Management

- **Multiple Application Windows** — Open and manage multiple application windows.
- **Window Movement** — Drag windows around the desktop.
- **Window Resizing** — Adjust application window dimensions.
- **Minimize and Maximize** — Control application window states.
- **Window Closing** — Close individual application windows.
- **Window Reuse** — Selecting an already-open application activates its existing window.
- **Application Window Identification** — Uses application identifiers to recognize and reuse existing application windows.
- **Window Positioning** — Positions newly opened application windows with an offset to help separate overlapping windows.
- **Updated Desktop Integration** — Connects built-in applications and utilities to the desktop window management system.

### Application Launcher

- **Application Launcher Module** — Provides a dedicated application launcher interface.
- **Desktop Integration** — Opens the launcher from the top panel and application dock.
- **Application Listing** — Organizes available applications into individual application entries.
- **Application Cards** — Displays application icons, names, descriptions, and categories.
- **Application Search** — Filters applications using their names, descriptions, categories, and identifiers.
- **Application Selection** — Emits an application identifier when an application is selected.
- **Application Launching** — Opens selected applications through the existing desktop window manager.
- **Window Integration** — Closes the launcher after an application is selected.
- **Application Categories** — Organizes applications into System, Utilities, Personalization, and Productivity categories.
- **Category Filtering** — Filters the application list according to the selected category.
- **Favorites** — Allows users to mark applications as favorites and view them separately.
- **Recently Opened Applications** — Keeps a list of recently opened applications.
- **Persistent Launcher Preferences** — Saves launcher preferences in `data/launcher_preferences.json`.
- **Expanded Application Listing** — Includes the newer system, productivity, and utility applications.
- **Productivity Applications** — Includes Notes, Clipboard Manager, and Task Manager.
- **Utilities Category** — Includes tools such as File Manager, Terminal, Storage Analyzer, System Cleanup, Backup Manager, and Backup History.
- **System Applications** — Includes System Monitor, Process Manager, Network Manager, Network Monitor, Security Center, and System Resource Alerts.
- **Activity Center Launcher Entry** — Adds System Activity Center to the Application Launcher.
- **Expanded Application Organization** — Maintains application entries across their respective categories.
- **Desktop Application Identifier Integration** — Uses application identifiers that correspond to the desktop's registered application entries.
- **Centralized Application Launching** — Sends selected application identifiers to the desktop instead of creating application windows independently.
- **Launcher and Desktop Coordination** — Coordinates application selection, launcher closure, and application opening through the desktop integration.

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
- **Search Result Status** — Displays search progress, matching result counts, and messages when no results are found.
- **Desktop Window Integration** — Uses the existing desktop application management system when launching applications from search.
- **Expanded Application Search** — Includes supported applications and utilities such as Network Monitor, Backup History, and System Activity Center.
- **Activity Center Search Integration** — Includes System Activity Center in the searchable application list so users can find and launch it through Universal Search.

*Note: Universal Search searches applications and supported settings categories directly. File searching is limited to configured common Windows user directories, including Desktop, Documents, Downloads, Pictures, Videos, and Music. The search worker has a scan limit and a maximum result count. Runtime testing is required to confirm keyboard shortcuts, application launching, file searching, and file opening.*

### Quick Settings

- **Quick Settings Interface** — Provides a dedicated interface for frequently used desktop preferences.
- **Desktop Integration** — Opens Quick Settings from the top panel and application dock.
- **System Overview** — Displays CPU, RAM, and disk usage through live progress indicators.
- **CPU Usage Monitoring** — Displays current processor utilization as a percentage.
- **Memory Usage Monitoring** — Displays current RAM utilization as a percentage.
- **Disk Usage Monitoring** — Displays current disk utilization alongside CPU and RAM usage.
- **Automatic System Updates** — Refreshes CPU, memory, and disk information periodically.
- **Manual Refresh** — Allows users to manually refresh system usage information.
- **Desktop Shortcut Controls** — Enable or disable desktop shortcuts.
- **Clock Controls** — Enable or disable the desktop clock.
- **System Status Controls** — Show or hide desktop system status indicators.
- **Notification Controls** — Enable or disable notifications.
- **Theme Selection** — Switch between Dark and Light themes.
- **Accent Color Selection** — Choose between Cyan, Blue, Purple, and Green.
- **Settings Integration** — Uses the shared Settings Manager to save preference changes.
- **Live Desktop Updates** — Sends settings change signals to the desktop so supported preferences can be applied immediately.

*Note: Individual controls and their runtime behavior still require testing.*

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

*Note: Lock Screen and Sleep Mode currently display simulated responses. They do not yet lock the Windows session or suspend the computer. Restart and Shut Down are designed to restart or close Novux only.*

### System Monitor

- **CPU Usage** — Displays real-time processor usage.
- **RAM Usage** — Displays memory utilization.
- **Disk Usage** — Displays system drive utilization.
- **Hardware Information** — Shows processor details, core counts, total RAM, and system drive capacity.
- **Network Monitoring** — Includes network upload and download monitoring.
- **Automatic Updates** — Refreshes system statistics periodically.
- **Disk Usage Caching** — Reduces repeated disk-usage queries by temporarily caching disk information.
- **Network Speed Calculation** — Uses elapsed time to calculate network transfer rates.

### Performance History

- **Performance History Interface** — Provides a dedicated application for viewing recent system performance information.
- **CPU Usage History** — Displays recorded processor usage over time through a live chart.
- **Memory Usage History** — Displays recorded memory utilization over time.
- **Disk Usage History** — Displays recorded disk utilization over time.
- **Performance Charts** — Uses custom chart widgets to visualize collected system resource readings.
- **Performance Statistics** — Displays minimum, maximum, and average usage values for monitored resources.
- **Automatic Data Collection** — Collects CPU, memory, and disk usage readings periodically.
- **Reading History** — Keeps a limited number of recent performance readings in memory.
- **Pause and Resume** — Allows users to pause and resume performance data collection.
- **Clear History** — Provides an option to clear the currently collected performance readings.
- **Desktop Integration** — Connects Performance History to the desktop application management system.
- **Application Launcher Integration** — Adds Performance History to the Application Launcher.

*Note: Performance History currently stores readings in memory and does not preserve historical data after the application closes. Runtime testing is still required.*

### System Resource Alerts

- **Resource Alerts Interface** — Provides a dedicated application for monitoring system resource usage and reviewing resource warning thresholds.
- **CPU Monitoring** — Tracks processor utilization and compares it against a configurable warning threshold.
- **RAM Monitoring** — Tracks memory utilization and compares it against a configurable warning threshold.
- **Disk Monitoring** — Tracks disk utilization and compares it against a configurable warning threshold.
- **Configurable Thresholds** — Allows users to set CPU, memory, and disk usage warning percentages.
- **Default Warning Thresholds** — Uses initial thresholds of 85% for CPU, 85% for memory, and 90% for disk usage.
- **Automatic Resource Updates** — Refreshes monitored resource information periodically.
- **Resource Status Indicators** — Displays current resource readings and their warning status.
- **Automatic Notifications** — Can generate notifications when monitored resource usage reaches a configured threshold.
- **Notification Toggle** — Provides a control for enabling or disabling automatic resource warning notifications.
- **Notification Cooldown** — Uses a cooldown for each monitored resource to reduce repeated warning notifications.
- **Notification Manager Integration** — Sends resource warnings through the existing Notification Manager.
- **Settings Integration** — Uses the shared Settings Manager to store resource alert preferences and thresholds.
- **Desktop Integration** — Registers Resource Alerts with the main desktop application management system.
- **Desktop Shortcut** — Adds a direct desktop shortcut for opening Resource Alerts.
- **Application Dock Integration** — Adds Resource Alerts to the desktop application dock.
- **Dashboard Access** — Provides access to Resource Alerts from the desktop dashboard.
- **Startup Application Mapping** — Includes the Resource Alerts application identifier in the desktop startup application mapping.

*Note: Resource Alerts is designed to provide threshold-based warnings for CPU, memory, and disk usage. Runtime testing is still required to verify resource readings, threshold settings, notification behavior, and Settings Manager compatibility.*

### System Diagnostics Center

- **System Diagnostics Interface** — Provides a dedicated application for reviewing selected computer and operating-system information.
- **Diagnostic Overview** — Displays a summary of the latest diagnostic results.
- **Processor Check** — Retrieves current CPU utilization and available physical and logical processor core counts through `psutil`.
- **Memory Check** — Displays memory utilization, total installed memory, and currently available memory through `psutil`.
- **Storage Check** — Inspects accessible drives and reports their utilization and available free space.
- **Low-Storage Warning** — Marks a drive for attention when its reported utilization reaches the configured check threshold of 95%.
- **Network Connectivity Check** — Attempts a short, timeout-limited external TCP connection to determine whether external connectivity can be confirmed.
- **Operating System Information** — Displays operating-system name, version, release, architecture, Python version, and system uptime when available.
- **Process Count Check** — Retrieves the number of process IDs reported by `psutil`.
- **Diagnostic Statuses** — Displays Healthy, Warning, Error, or Unavailable statuses according to the results returned by each check.
- **Background Diagnostics** — Runs the diagnostic checks in a `QThread` worker to help keep the interface responsive.
- **Progress Information** — Displays which diagnostic category is currently being checked.
- **Manual Diagnostics Refresh** — Allows users to run the complete set of checks again.
- **Last Check Timestamp** — Displays the time at which the most recent diagnostic run completed.
- **Optional psutil Dependency** — Reports relevant checks as unavailable when `psutil` is not installed instead of assuming that system readings can be retrieved.
- **Desktop Integration** — Registers System Diagnostics Center with the desktop application window management system.
- **Desktop Shortcut** — Adds a direct desktop shortcut for opening System Diagnostics Center.
- **Application Dock Integration** — Adds System Diagnostics Center to the application dock.
- **Dashboard Access** — Adds System Diagnostics Center to the dashboard quick-access shortcuts.
- **Startup Application Mapping** — Adds `system_diagnostics` to the desktop startup application mapping.
- **Dedicated QSS Styling** — Adds styling for the diagnostics overview, result cards, status labels, progress indicator, and action button.

*Note: System Diagnostics performs software-level checks using information exposed by the operating system and available Python libraries. It does not perform hardware stress tests, repair hardware, modify Windows settings, or guarantee that every component is healthy. The network check depends on external connectivity to the tested endpoint. Application Launcher and Universal Search entries have not yet been added. Runtime testing is still required.*

### Process Manager

- **Running Process List** — Displays currently running system processes.
- **Process Information** — Shows process IDs (PID), names, CPU usage, and memory consumption.
- **Process Search** — Searches for processes using their names or PIDs.
- **Search Optimization** — Prepares lowercase process names during list retrieval to reduce repeated string conversions while filtering.
- **Manual Refresh** — Refreshes the process list when needed.
- **Automatic Refresh** — Updates the process list periodically.
- **Table Update Optimization** — Temporarily disables table updates while rebuilding process rows to reduce unnecessary interface redraws.
- **Process Identity Verification** — Stores process creation-time information with each displayed entry and checks the process identity again before termination to reduce the risk of acting on a reused PID.
- **End Process** — Allows users to terminate selected processes with a confirmation prompt.
- **Process Protection** — Includes basic safeguards for selected protected processes.
- **Error Handling** — Handles processes that become inaccessible or terminate while the list is being refreshed.
- **Timer Cleanup** — Stops the automatic refresh timer when the Process Manager window closes.

*Note: Process Manager still requires runtime testing to verify refresh behavior, search results, process identity checks, and termination safeguards on the target Windows system.*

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
- **Desktop Settings** — Configures the visibility of desktop shortcuts, the clock, and system status indicators.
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
- **New Module Styling** — Includes styling for the newer application modules.
- **Launcher Styling** — Includes dedicated QSS styling for application cards, search fields, category controls, and launcher labels.
- **Universal Search Styling** — Includes styling for search results, search controls, section labels, and search status information.
- **Quick Settings Styling** — Adds dedicated QSS styling for Quick Settings interface elements.
- **Network Monitor Styling** — Adds styling for Network Monitor interface elements.
- **Backup History Styling** — Adds styling for Backup History interface elements.
- **Persistent Preferences** — Reads saved appearance settings from the centralized JSON configuration.

*Note: Wallpaper choices currently use background colors rather than image files. QSS selectors may require adjustment to match the object names used in individual applications. Appearance customization requires continued runtime testing and visual refinement.*

### Notification System

- **Notification Manager** — Provides a centralized module for managing desktop notifications.
- **Notification Center** — Provides a dedicated application window for viewing notifications.
- **Notification Access** — Adds a notification entry point to the desktop interface.
- **Unread Notification Count** — Displays an unread notification counter on the desktop.
- **Notification Updates** — Uses signals to notify the desktop when notification data changes.
- **Notification Settings Integration** — Connects notification availability to the notification preference in System Settings.
- **Notification Categories** — Organizes notifications into supported categories, including System, Applications, Security, and Updates.
- **Security Notifications** — Allows Security Center to send notifications through the existing Notification Manager.
- **Resource Warning Notifications** — Allows System Resource Alerts to send CPU, memory, and disk usage warnings through the existing Notification Manager.
- **Quick Scan Notification** — Creates a Security-category notification when the Microsoft Defender Quick Scan command completes successfully.
- **Notification Cooldown** — Resource Alerts uses a per-resource cooldown to reduce repeated warning notifications.
- **Activity Manager Connection** — Sends newly created notification information to the Activity Manager for activity history recording.
- **Notification Persistence** — Stores notification records locally in `data/notifications.json`.
- **Notification History Limit** — Keeps a limited number of recent notification records.
- **Notification Management** — Supports retrieving, searching, filtering, marking, and removing notification records.
- **Notification Read State** — Supports marking individual notifications or all notifications as read.
- **Notification Category Management** — Supports retrieving notification records by category.
- **Notification Storage Handling** — Uses JSON data handling to preserve notification information between sessions.

*Note: Notification display, unread counter updates, and notification generation from other applications still require runtime testing and further integration.*

### System Activity Center

- **Activity Center Interface** — Provides a dedicated application for reviewing recent Novux system and application activity.
- **Activity Manager** — Introduces a centralized manager responsible for recording, retrieving, filtering, and managing activity history.
- **Application Activity Tracking** — Records when built-in Novux applications are opened and closed through the desktop application management system.
- **Notification Activity Tracking** — Records notification events received through the existing Notification Manager.
- **Activity Categories** — Organizes recorded events into categories, including Applications, System, Security, Storage, Network, and Updates.
- **Activity Descriptions** — Stores activity titles, descriptions, application information, categories, and event types.
- **Activity Search** — Allows users to search recorded activities using the search field.
- **Category Filtering** — Filters activity history according to the selected category.
- **Activity Listing** — Displays recorded events in a dedicated activity list.
- **Activity Details** — Allows users to view additional information about a selected activity.
- **Remove Selected Activity** — Provides an option to remove an individual activity entry.
- **Clear Activity History** — Allows users to clear the stored activity history.
- **Automatic Activity Updates** — Uses signals to update the Activity Center when new activities are recorded or existing entries change.
- **Local JSON Storage** — Stores activity history in `data/activity_history.json`.
- **Activity History Limit** — Keeps a maximum of 300 activity entries to limit the amount of stored history.
- **Activity Data Protection** — Uses temporary-file writing and file replacement when saving activity history to reduce the risk of incomplete JSON writes.
- **Activity Record Handling** — Normalizes stored activity records and returns copies when activity information is retrieved.
- **Activity Retrieval** — Supports retrieving recent activities, individual records, and records grouped by category.
- **Activity Search and Filtering** — Supports searching and filtering activity records.
- **Activity Removal** — Supports removing an individual activity record.
- **Activity History Clearing** — Supports clearing all stored activity records.
- **Desktop Integration** — Connects System Activity Center to the desktop application management system.
- **Desktop Shortcut** — Provides direct access to System Activity Center from the desktop.
- **Application Dock Integration** — Adds System Activity Center to the application dock.
- **Dashboard Access** — Provides access to System Activity Center through the desktop dashboard.
- **Startup Application Mapping** — Includes the Activity Center application identifier in the desktop startup application mapping.
- **Application Launcher Integration** — Adds System Activity Center to the Application Launcher.
- **Universal Search Integration** — Makes System Activity Center searchable through Universal Search.

*Note: System Activity Center currently records application opening and closing events and notification activity through the implemented desktop and Notification Manager connections. It should not yet be considered a complete log of every Windows or Novux system event. Runtime testing is still required.*

### System Information

- **System Information Interface** — Provides a dedicated application for viewing computer information.
- **Operating System Details** — Displays the operating system name, version, release, and architecture.
- **Processor Information** — Shows processor details, physical and logical CPU core counts, current CPU utilization, and current processor frequency when available.
- **Memory Information** — Displays physical RAM information, including total, used, available memory, and usage percentage.
- **Storage Information** — Provides information about the system drive, including total capacity, used space, available free space, and storage utilization.
- **Network Information** — Displays the computer hostname, available local IPv4 addresses, and active network interfaces.
- **Device Information** — Shows the computer hostname and Python version.
- **System Uptime** — Displays the system's last boot time and how long the system has been running.
- **Java Engine Information** — Adds a dedicated section for information retrieved from the Novux Java backend.
- **Java Engine Connection Status** — Displays whether the Java Engine is connected, offline, or unavailable when requesting backend information.
- **Java Engine Version** — Displays the Java engine name and engine version.
- **Java Runtime Information** — Displays the installed Java version, runtime version, and Java vendor reported by the backend.
- **Java Operating System Information** — Displays the operating-system name, version, and architecture reported by Java.
- **Java Processor Information** — Displays the number of processors available to the Java runtime.
- **JVM Memory Information** — Displays Java Virtual Machine memory usage and maximum memory allocation in megabytes.
- **Java Engine Uptime** — Displays how long the Java engine process has been running.
- **System Load Average** — Displays the system load average when supported by the operating system. Unsupported values are presented as unavailable.
- **Python–Java Request Integration** — Sends a `system_info` request through the existing Java Engine Manager instead of starting a separate Java process.
- **Request Identification** — Uses a unique request identifier to associate the Java response with the corresponding System Information request.
- **Java Response Handling** — Receives Java engine responses through the manager's response signal and updates the Java Engine information section when the matching response succeeds.
- **Refresh Information** — Allows users to refresh the displayed Python and Java system information.
- **Copy System Report** — Provides an option to copy the system information report, including the Java Engine section.
- **Desktop Java Integration** — Passes the existing Java Engine Manager to the System Information application through the desktop application-opening system.

*Note: The MEMORY section reports the computer's physical RAM through `psutil`. JVM Memory reports memory allocated to and used by the Java process; it is not the same as the computer's physical RAM. System load average may be unsupported on Windows and is displayed as unavailable when the Java runtime does not provide a supported value. The Java `system_info` command and Python–Java request handling have been tested. The integrated System Information screen still requires runtime verification.*

### Desktop Widget Center

- **Desktop Widget Module** — Introduces a dedicated widget interface for displaying useful system information.
- **Digital Clock** — Displays the current time with a live clock.
- **Date Display** — Shows the current date.
- **CPU Usage Widget** — Displays processor utilization through a progress indicator.
- **Memory Usage Widget** — Displays RAM utilization and memory information.
- **Storage Usage Widget** — Displays system drive utilization.
- **System Information Widget** — Presents additional system details.
- **System Uptime** — Displays how long the computer has been running.
- **Automatic Updates** — Refreshes clock and system resource information periodically.
- **Manual Refresh** — Includes a refresh control for updating displayed information.
- **Widget Card Layout** — Organizes information into separate cards using the Novux dark visual style.

*Note: The Desktop Widget Center module has been added in code. Desktop integration and runtime testing remain pending.*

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
- **Desktop Integration** — Opens Storage Analyzer through a dedicated desktop shortcut and application window.
- **Window Management Integration** — Uses the existing Novux desktop window management system.

*Note: Storage Analyzer scans only the folder selected by the user and does not delete or modify files. Worker-side interruption support still needs to be connected to the interface before users can cancel scans directly. Runtime testing is still required.*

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

*Note: Security Center is an informational interface that works with selected Windows security features. It does not replace Microsoft Defender or Windows Security. Windows Update currently opens the Windows Update settings page rather than retrieving live update status. Firewall Settings currently opens Windows security settings rather than a separate firewall-specific page. Quick Scan execution and security checks still require runtime testing.*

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

### Network Monitor

- **Network Monitor Interface** — Provides a dedicated application for monitoring current network activity.
- **Upload Rate** — Displays the current system-wide upload rate.
- **Download Rate** — Displays the current system-wide download rate.
- **Total Data Sent** — Displays the cumulative amount of data transmitted.
- **Total Data Received** — Displays the cumulative amount of data received.
- **Network Interface Listing** — Displays available network interfaces and their reported activity.
- **Interface Information** — Shows interface status and sent and received data.
- **Automatic Refresh** — Uses a `QTimer` to refresh network statistics periodically.
- **Manual Refresh** — Allows users to manually update displayed network information.
- **Error Handling** — Displays an error status if network information cannot be retrieved.
- **Desktop Integration** — Connects Network Monitor to the desktop application management system.
- **Application Launcher Integration** — Adds Network Monitor to the Application Launcher under the System category.
- **Universal Search Integration** — Makes Network Monitor searchable through Universal Search.
- **QSS Styling** — Includes dedicated stylesheet rules for the Network Monitor interface.

*Note: Network Monitor uses system-wide network counters provided by `psutil`. It does not identify network usage by individual applications. Runtime testing is still required.*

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

*Note: Backup Manager currently creates ZIP archives from selected folders. It should not be treated as a complete automated backup or recovery system. Users should verify that created archives contain the files they expect.*

### Backup History

- **Backup History Interface** — Provides a dedicated application for viewing previously created backup archives.
- **Backup Directory Scanning** — Searches the project's `backups` directory for ZIP archives.
- **Archive Listing** — Displays available backup archives in a list.
- **Archive Information** — Shows archive names, file sizes, and modification dates.
- **Archive Content Inspection** — Allows users to inspect the files and folders contained in a selected ZIP archive.
- **Manual Refresh** — Refreshes the displayed backup archive list.
- **Open Backup Folder** — Provides a shortcut to open the local backups directory through Windows.
- **Delete Backup** — Allows users to delete a selected backup archive after confirmation.
- **Deletion Path Validation** — Uses resolved-path checks to restrict deletion to files inside the configured backup directory.
- **Desktop Integration** — Connects Backup History to the desktop application management system.
- **Application Launcher Integration** — Adds Backup History to the Application Launcher under the Utilities category.
- **Universal Search Integration** — Makes Backup History searchable through Universal Search.
- **QSS Styling** — Includes dedicated stylesheet rules for the Backup History interface.

*Note: Backup History currently provides archive listing, inspection, and deletion. It does not restore files or extract backups. Deletion should be used carefully because removed archives may not be recoverable. Runtime testing is still required.*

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

### Java Backend Engine

Novux introduces a Java backend engine alongside its existing Python desktop environment. The hybrid architecture is designed to keep the graphical interface and existing desktop applications in Python while gradually moving selected backend responsibilities into Java.

#### Java Engine Foundation

- **Java 25** — Uses Java 25 as the backend development platform.
- **Maven Project** — Uses Maven to manage the Java engine project, dependencies, compilation, and packaging.
- **Engine Entry Point** — Implements `com.novux.Main` as the main Java engine entry point.
- **Command Handler** — Uses `EngineCommandHandler` to process incoming backend requests.
- **Response Structure** — Uses `EngineResponse` to produce structured JSON responses.
- **JSON Processing** — Uses Jackson Databind to serialize and deserialize JSON messages.
- **Executable JAR** — Packages the backend into a runnable JAR using the Maven Shade Plugin.
- **Version Information** — Provides engine name, version, Java version, and operating-system information.
- **Ping Command** — Supports a `ping` command to verify that the Java engine can receive and respond to requests.
- **Health Check Command** — Supports a `health_check` command that reports engine health and runtime information.
- **Version Command** — Supports a `version` command for retrieving backend version information.
- **System Information Command** — Supports a `system_info` command for retrieving operating-system, Java runtime, processor, JVM memory, uptime, and system load information.
- **System Information Response** — Returns structured information including engine name, engine version, operating-system name and version, architecture, Java version, runtime version, vendor, available processors, JVM memory usage, maximum JVM memory, uptime, and system load average.
- **JVM Memory Monitoring** — Retrieves Java Virtual Machine memory information through the Java runtime management interface.
- **Operating System Information** — Uses Java runtime system properties to retrieve operating-system and architecture information.
- **Runtime Information** — Retrieves Java runtime and vendor details from the Java environment.
- **JSON Lines Protocol** — Processes one JSON request per input line and returns one JSON response per output line.
- **Standard Output Protocol** — Keeps structured JSON responses on standard output.
- **Standard Error Logging** — Sends engine startup and shutdown messages to standard error to avoid interfering with JSON communication.

#### Python–Java Integration

- **Java Engine Manager** — Introduces `core/java_engine_manager.py` to manage the Java backend from Python.
- **PySide6 QProcess** — Uses `QProcess` to start and manage the Java engine as a separate process.
- **Automatic Engine Startup** — Starts the Java engine from the Novux desktop application.
- **Process State Monitoring** — Checks whether the Java backend process is running before sending requests.
- **JSON Request Serialization** — Converts Python requests into JSON messages before sending them to Java.
- **Request Identifiers** — Assigns unique request IDs to distinguish individual backend requests.
- **JSON Lines Communication** — Sends requests through the Java process input channel and reads responses from its output channel.
- **Response Parsing** — Parses incoming JSON responses and emits them through a PySide6 signal.
- **Buffered Output Processing** — Buffers standard output and processes complete JSON response lines.
- **Error Handling** — Handles missing JAR files, failed process startup, invalid responses, and request serialization errors.
- **Standard Error Handling** — Reads Java engine error output separately from structured responses.
- **Engine Lifecycle Signals** — Provides signals for engine startup, shutdown, response reception, and errors.
- **Graceful Shutdown** — Closes the Java process input channel to allow the engine to finish cleanly.
- **Python Package Integration** — Exposes `JavaEngineManager` through `core/__init__.py`.
- **System Information Requests** — Allows Python applications to request Java system information through the existing Java Engine Manager.
- **System Information Response Routing** — Uses the manager's response signal to deliver Java responses to connected application components.
- **Request ID Matching** — Uses unique request identifiers to prevent unrelated Java responses from being treated as the requested system information result.

#### Desktop Java Integration

- **Desktop Engine Initialization** — Creates a Java Engine Manager instance in the main Novux desktop.
- **Automatic Startup Integration** — Starts the Java engine during desktop initialization.
- **Java Engine Status Display** — Adds a Java engine status indicator to the desktop top panel.
- **Connection Status** — Displays whether the Java engine is starting, connected, healthy, offline, or reporting an error.
- **Periodic Health Checks** — Sends health-check requests periodically while the desktop is running.
- **Health Response Handling** — Updates the displayed engine status based on responses from the Java backend.
- **Desktop Shutdown Integration** — Stops the Java health-check timer and requests a graceful engine shutdown when Novux closes.
- **Process Cleanup** — Waits for the Java process to stop and provides a termination fallback if it does not exit within the configured shutdown period.
- **System Information Application Integration** — Passes the existing Java Engine Manager to the System Information application when it is opened from the desktop.
- **Shared Java Process** — Uses the Java engine process already managed by the desktop instead of launching an additional backend process for System Information.

#### Java Engine Testing

- **Maven Build Verification** — Successfully builds the Java engine using `mvn clean package`.
- **JAR Execution Test** — Successfully starts the packaged Java engine using the Java command.
- **Manual Protocol Test** — Tests the `ping`, `health_check`, `version`, and `system_info` commands through JSON Lines input.
- **System Information Command Test** — Confirms that the Java engine returns operating-system, architecture, Java runtime, processor, JVM memory, uptime, and system load information.
- **Python Connection Test** — Uses `test_java_engine.py` to verify communication between Python and Java.
- **Request and Response Verification** — Confirms that Python can send JSON requests and receive structured Java responses.
- **Four-Command Integration Test** — Successfully tests `ping`, `health_check`, `version`, and `system_info` through the Python Java Engine Manager.
- **Desktop Runtime Verification** — Confirms that the Novux desktop launches with the Java engine integrated.
- **Engine Health Indicator Verification** — Confirms that the desktop top panel reports the Java engine as connected and healthy.
- **System Information Application Integration** — Implements the connection between the System Information application and the existing Java Engine Manager. Separate runtime verification of the updated application interface is still required.

*Note: The Java backend currently provides its foundation, command handling, protocol communication, process management, health monitoring, and a system information command. The Python System Information application continues to provide its own operating-system and hardware information through Python libraries while requesting additional JVM and runtime information from Java. The Java engine does not yet replace the existing Python system utilities. Diagnostics services, logging services, and additional backend responsibilities remain under development.*

## Technologies Used

- **Python 3.14** — Main programming language for the desktop environment and existing applications.
- **Java 25** — Backend programming language for the Novux Java Engine.
- **PySide6** — Desktop application framework.
- **Qt Style Sheets (QSS)** — Interface styling and customization.
- **psutil** — System monitoring, process management, network counters, disk information, and resource usage alerts.
- **QThread** — Background file searching, storage scanning, cleanup scanning, backup processing, and System Diagnostics checks.
- **QProcess** — Manages the Java backend process and enables communication between Python and Java.
- **Maven** — Java project build and dependency management.
- **Jackson Databind** — JSON serialization and deserialization for Java engine communication.
- **JSON Lines** — Request and response protocol between the Python desktop and Java backend.
- **Maven Shade Plugin** — Packages the Java engine and its dependencies into an executable JAR.
- **Java Standard Library** — Provides Java process input/output handling, operating-system information, and backend functionality.
- **heapq** — Maintains the largest-file list efficiently during Storage Analyzer scans.
- **time and process metadata** — Supports elapsed-time calculations and process identity checks where required.
- **uuid** — Generates unique request identifiers for Python–Java communication and System Information requests.
- **QTimer** — Periodic updates for system and network information, performance history, resource monitoring, and Java engine health checks.
- **QObject Signals** — Communicates changes between application managers and interface components.
- **PowerShell** — Retrieves selected Microsoft Defender and Windows Firewall information and requests Defender Quick Scans.
- **platform, socket, time, and os** — Provide operating-system details, network connectivity checks, uptime calculations, and drive inspection for System Diagnostics.
- **Windows Security URI Protocols** — Opens supported Windows security settings.
- **Windows Registry (`winreg`)** — Read-only inspection of startup entries.
- **JSON** — Local settings, launcher preferences, notes, clipboard history, tasks, calendar events, activity history, notifications, and other application data storage.
- **ZIP Archives (`zipfile`)** — Used by Backup Manager to create and Backup History to inspect local compressed backups.
- **os and pathlib** — File-system and directory operations.
- **Visual Studio Code** — Development environment.

## Project Structure

```text
Novux/
├── main.py
├── desktop/
│   └── desktop.py
├── apps/
│   ├── __init__.py
│   ├── application_launcher.py
│   ├── universal_search.py
│   ├── quick_settings.py
│   ├── power_menu.py
│   ├── desktop_widgets.py
│   ├── performance_history.py
│   ├── resource_alerts.py
│   ├── system_diagnostics.py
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
├── core/
│   ├── __init__.py
│   └── java_engine_manager.py
├── java-engine/
│   ├── pom.xml
│   ├── src/
│   │   └── main/
│   │       └── java/
│   │           └── com/
│   │               └── novux/
│   │                   ├── Main.java
│   │                   ├── core/
│   │                   │   └── EngineCommandHandler.java
│   │                   └── protocol/
│   │                       └── EngineResponse.java
│   └── target/
│       └── novux-java-engine-1.0.0.jar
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
├── test_java_engine.py
├── requirements.txt
└── README.md
```

*The project structure above represents the main modules and directories. Some filenames and folders may differ depending on the current project version. The `data/` directory and its JSON files are generated automatically by the relevant Novux managers when they initialize and save application data. The `backups/` directory is used by Backup Manager to store local ZIP archives and by Backup History to inspect and manage those archives. The Java engine's `target/` directory is generated by Maven when the project is built and contains the packaged executable JAR.*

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

### 5. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 6. Verify Java Installation

Novux's Java backend requires Java 25 or a compatible Java runtime.

```powershell
java -version
```

### 7. Verify Maven Installation

Maven is required to build the Java backend.

```powershell
mvn -version
```

### 8. Build the Java Engine

From the Novux project root:

```powershell
cd .\java-engine
mvn clean package
```

After a successful build, the executable JAR is generated at:

```text
java-engine/target/novux-java-engine-1.0.0.jar
```

Return to the project root:

```powershell
cd ..
```

### 9. Run Novux

```powershell
python main.py
```

*Note: The Java engine is started automatically by the Novux desktop after the Java integration has been initialized. The executable JAR must exist before the desktop can launch the backend successfully.*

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
| Application Launcher Expanded Application List | Updated in Code |
| Activity Center Launcher Entry | Updated in Code |
| Application Launcher Runtime Testing | Pending |
| Universal Search Module | Implemented in Code |
| Universal Search Application Search | Implemented in Code |
| Universal Search File and Folder Search | Implemented in Code |
| Universal Search Settings Search | Implemented in Code |
| Universal Search Keyboard Shortcut | Implemented in Code |
| Universal Search Desktop Integration | Implemented in Code |
| Universal Search File Opening | Implemented in Code |
| Universal Search Expanded Application List | Updated in Code |
| Activity Center Universal Search Entry | Updated in Code |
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
| Performance History Module | Added in Code |
| Performance History Charts | Implemented in Code |
| Performance History Statistics | Implemented in Code |
| Performance History Pause and Resume | Implemented in Code |
| Performance History Clear Function | Implemented in Code |
| Performance History Desktop Integration | Implemented in Code |
| Performance History Launcher Integration | Implemented in Code |
| Performance History Runtime Testing | Pending |
| System Resource Alerts Module | Added in Code |
| Resource Alerts CPU Monitoring | Implemented in Code |
| Resource Alerts RAM Monitoring | Implemented in Code |
| Resource Alerts Disk Monitoring | Implemented in Code |
| Resource Alerts Configurable Thresholds | Implemented in Code |
| Resource Alerts Notification Integration | Implemented in Code |
| Resource Alerts Settings Integration | Implemented in Code |
| Resource Alerts Desktop Integration | Implemented in Code |
| Resource Alerts Runtime Testing | Pending |
| System Diagnostics Center Module | Added in Code |
| Diagnostics Processor Check | Implemented in Code |
| Diagnostics Memory Check | Implemented in Code |
| Diagnostics Storage Check | Implemented in Code |
| Diagnostics Network Connectivity Check | Implemented in Code |
| Diagnostics Operating System Information | Implemented in Code |
| Diagnostics Process Count Check | Implemented in Code |
| Diagnostics Background Worker | Implemented in Code |
| Diagnostics Status Summary | Implemented in Code |
| Diagnostics Desktop Integration | Implemented in Code |
| Diagnostics Desktop Shortcut | Implemented in Code |
| Diagnostics Dock Integration | Implemented in Code |
| Diagnostics Dashboard Access | Implemented in Code |
| Diagnostics Startup Application Mapping | Implemented in Code |
| Diagnostics QSS Styling | Added in Code |
| Diagnostics Application Launcher Integration | Pending |
| Diagnostics Universal Search Integration | Pending |
| Diagnostics Runtime Testing | Pending |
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
| Settings Stylesheet | Implemented |
| Launcher QSS Styling | Added in Code |
| Universal Search QSS Styling | Added in Code |
| Notification Manager | Updated in Code |
| Notification Center | Initial Implementation |
| Notification Counter Integration | Implemented in Code |
| Notification Settings Integration | Implemented in Code |
| Notification Category Management | Implemented in Code |
| Notification Search and Filtering | Implemented in Code |
| Notification Read State Management | Implemented in Code |
| Notification JSON Persistence | Implemented in Code |
| Notification History Limit | Implemented in Code |
| Notification Activity Integration | Implemented in Code |
| Notification Runtime Testing | Pending |
| System Information | Updated in Code |
| System Information Desktop Integration | Updated in Code |
| System Information Operating System Details | Implemented in Code |
| System Information Processor Details | Implemented in Code |
| System Information Physical Memory Details | Implemented in Code |
| System Information Storage Details | Implemented in Code |
| System Information Network Details | Implemented in Code |
| System Information Runtime Details | Implemented in Code |
| System Information Java Engine Section | Implemented in Code |
| System Information Java Backend Request | Implemented in Code |
| System Information Java Response Handling | Implemented in Code |
| System Information Request ID Matching | Implemented in Code |
| System Information Java Engine Version Display | Implemented in Code |
| System Information JVM Memory Display | Implemented in Code |
| System Information Java Runtime Display | Implemented in Code |
| System Information Java Uptime Display | Implemented in Code |
| System Information Copy Report Integration | Implemented in Code |
| System Information Updated Runtime Testing | Pending |
| Desktop Widget Center Module | Added in Code |
| Desktop Widget Desktop Integration | Pending |
| Desktop Widget Runtime Testing | Pending |
| Storage Analyzer Module | Added in Code |
| Storage Analyzer Drive Detection | Implemented in Code |
| Storage Analyzer Background Folder Scanning | Implemented in Code |
| Storage Analyzer Largest Files | Implemented in Code |
| Storage Analyzer Largest File Tracking Optimization | Implemented in Code |
| Storage Analyzer Periodic Scan Progress | Implemented in Code |
| Storage Analyzer Scan Interruption Support | Implemented in Code |
| Storage Analyzer Symbolic Link Handling | Implemented in Code |
| Storage Analyzer Scan Error Handling | Implemented in Code |
| Storage Analyzer Runtime Testing | Pending |
| Startup Manager Module | Added in Code |
| Startup Manager Registry Inspection | Implemented in Code |
| Startup Manager Startup Folder Inspection | Implemented in Code |
| Startup Manager Search and Filtering | Implemented in Code |
| Startup Manager Read-Only Operation | Implemented in Code |
| Startup Manager Runtime Testing | Pending |
| Security Center Module | Added in Code |
| Microsoft Defender Status Check | Implemented in Code |
| Real-Time Protection Status Check | Implemented in Code |
| Windows Firewall Profile Check | Implemented in Code |
| Security Recommendations | Implemented in Code |
| Microsoft Defender Quick Scan Command | Implemented in Code |
| Security Notification Integration | Implemented in Code |
| Security Center Desktop Integration | Implemented in Code |
| Security Center Launcher Integration | Implemented in Code |
| Security Center Universal Search Integration | Implemented in Code |
| Security Center Runtime Testing | Pending |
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
| ZIP Backup Creation | Implemented in Code |
| Background Backup Processing | Implemented in Code |
| Local Backup Storage | Implemented in Code |
| Backup Desktop Integration | Implemented in Code |
| Backup Launcher Integration | Implemented in Code |
| Backup Universal Search Integration | Implemented in Code |
| Backup Runtime Testing | Pending |
| Backup History Module | Added in Code |
| Backup ZIP Archive Detection | Implemented in Code |
| Backup Archive Content Inspection | Implemented in Code |
| Confirmed Backup Archive Deletion | Implemented in Code |
| Backup Directory Deletion Path Validation | Implemented in Code |
| Backup History Desktop Integration | Implemented in Code |
| Backup History Launcher Integration | Implemented in Code |
| Backup History Universal Search Integration | Implemented in Code |
| Backup History Runtime Testing | Pending |
| Notes Module | Implemented in Code |
| Notes Local JSON Storage | Implemented in Code |
| Clipboard Manager | Implemented in Code |
| Clipboard History Persistence | Implemented in Code |
| Task Manager | Implemented in Code |
| Task Local JSON Storage | Implemented in Code |
| Activity Manager Module | Updated in Code |
| Activity History Recording | Implemented in Code |
| Application Open and Close Tracking | Implemented in Code |
| Notification Activity Integration | Implemented in Code |
| Activity Category Management | Implemented in Code |
| Activity Search and Filtering | Implemented in Code |
| Activity Details Retrieval | Implemented in Code |
| Activity Removal | Implemented in Code |
| Activity History Clearing | Implemented in Code |
| Activity JSON Persistence | Implemented in Code |
| Activity Atomic JSON Saving | Implemented in Code |
| Activity History Limit | Implemented in Code |
| System Activity Center Interface | Implemented in Code |
| Activity Center Desktop Integration | Implemented in Code |
| Activity Center Desktop Shortcut | Implemented in Code |
| Activity Center Dock Integration | Implemented in Code |
| Activity Center Dashboard Access | Implemented in Code |
| Activity Center Startup Application Mapping | Implemented in Code |
| Activity Center Launcher Integration | Implemented in Code |
| Activity Center Universal Search Integration | Implemented in Code |
| Activity Center Runtime Testing | Pending |
| Java Engine Maven Project | Completed |
| Java Engine Main Entry Point | Implemented |
| Java Engine Command Handler | Implemented |
| Java Engine Response Structure | Implemented |
| Java Engine JSON Lines Protocol | Implemented |
| Java Engine Jackson Integration | Implemented |
| Java Engine Ping Command | Tested |
| Java Engine Health Check Command | Tested |
| Java Engine Version Command | Tested |
| Java Engine System Information Command | Implemented and Tested |
| Java Engine System Information Response | Implemented and Tested |
| Java Engine JVM Memory Information | Implemented and Tested |
| Java Engine Runtime Information | Implemented and Tested |
| Java Engine Maven Packaging | Completed |
| Java Engine Executable JAR | Built |
| Python Java Engine Manager | Implemented |
| Python QProcess Integration | Implemented |
| Python JSON Request Serialization | Implemented |
| Python Java Response Parsing | Implemented |
| Python Java Connection Test | Passed |
| Python Java System Information Request Test | Passed |
| Java Engine Desktop Integration | Implemented |
| Java Engine Top Panel Status Indicator | Implemented |
| Java Engine Automatic Startup | Implemented |
| Java Engine Periodic Health Monitoring | Implemented |
| Java Engine Graceful Shutdown | Implemented in Code |
| Java Engine Desktop Runtime Test | Passed |
| Java Engine Health Indicator Verification | Passed |
| System Information Java Engine Integration | Implemented in Code |
| System Information Java Engine Runtime Verification | Pending |
| Java System Diagnostics Service | Planned |
| Java Logging Service | Planned |
| Java Background Service Management | Planned |
| Expanded Desktop QSS Styling | Implemented in Code |
| Appearance Runtime Testing | Pending |

## Project Status

Novux is currently in active development. The project has progressed from a basic desktop interface into a desktop environment simulator with multiple built-in applications and system utilities.

The current implementation includes desktop window management, system monitoring, process management, an expanded File Manager, a built-in Terminal, System Settings, appearance customization, a Notification Center, a System Information application, and a System Power Menu. Recent performance-focused changes also optimize Storage Analyzer largest-file tracking and scan traversal, and improve Process Manager filtering, table refresh behavior, process identity checks, and timer cleanup. These changes are implemented in code and still require runtime testing.

System Diagnostics Center adds a dedicated software-level diagnostic interface. It runs processor, memory, storage, network connectivity, operating-system, and process-count checks through a background worker. Results are presented in individual cards with Healthy, Warning, Error, or Unavailable statuses, alongside an overview summary, progress information, and the time of the last completed check. The diagnostics module uses `psutil` for CPU, memory, storage, and process information when available, while Python standard-library modules provide operating-system details, uptime calculations, and a timeout-limited network connectivity check. The application is connected to the desktop through its application registration, desktop shortcut, dock shortcut, dashboard quick-access entry, and startup application mapping. Dedicated QSS rules have also been added for its interface. The diagnostics are informational checks only; they do not repair hardware, change Windows settings, or perform hardware stress tests. Application Launcher and Universal Search integration remain pending, and runtime testing is still required.

The Application Launcher provides a dedicated application browsing and launching experience. It includes application entries, search, category filtering, and application selection through the desktop's centralized window management system. The updated application list includes System Activity Center alongside the other available system, utility, and productivity applications. Launcher preferences are stored locally in `data/launcher_preferences.json`.

Universal Search introduces a centralized search interface for accessing applications, files, folders, and supported settings categories from the Novux desktop. It can be opened using `Ctrl + Space`, allowing users to search for built-in applications and files or folders in configured Windows user directories. Search results can be selected using the keyboard or mouse. Applications are opened through the desktop window manager, while files and folders are opened through their associated Windows applications. File searching is designed to run in the background to help keep the desktop responsive. The search interface also includes category filters, search suggestions, result counts, and a short delay before starting searches. System Activity Center is included in the expanded application search list. Runtime testing is still required.

Quick Settings provides quick access to system usage information, desktop visibility controls, notification preferences, theme selection, and accent color customization. It uses the shared Settings Manager to store preference changes.

The expanded File Manager introduces additional file management functionality, including creating, renaming, copying, moving, deleting, searching, and viewing properties of files and folders. It also supports persistent folder bookmarks. Its functionality is organized into separate modules to improve project structure and maintainability.

The built-in Terminal adds command-line functionality to the desktop environment by allowing users to execute supported commands and navigate directories without leaving Novux.

The System Settings application introduces centralized configuration management. It provides a dedicated interface for managing general, appearance, desktop, notification, and system preferences. Configuration values are stored locally in JSON format, allowing settings to persist between application sessions.

The Appearance Manager connects appearance preferences to the desktop interface. Users can select themes, accent colors, and wallpaper preferences. These choices are applied through dynamically updated Qt Style Sheets (QSS), with further runtime testing and visual refinement still required.

The Notification System introduces a centralized Notification Manager and a dedicated Notification Center. The desktop interface includes notification access and an unread notification counter. The Notification Manager supports System, Applications, Security, and Updates categories. It provides notification retrieval, category filtering, searching, read-state management, removal, and clearing functionality. Notification records are stored locally in `data/notifications.json`, with a limit on the number of retained notifications.

Security Center uses the Notification Manager to create a notification when the Microsoft Defender Quick Scan command completes successfully. System Resource Alerts also uses the Notification Manager to report CPU, memory, and disk usage warnings through the System category.

The Notification Manager is connected to the Activity Manager. This allows notification events to be recorded in the activity history separately from the notification records themselves. The two managers maintain their own JSON storage files and responsibilities.

The System Activity Center introduces a centralized activity history system for Novux. It uses a separate Activity Manager to record and manage application and notification events. Application opening and closing events are recorded through the desktop application management system, while notification events are connected through the existing Notification Manager.

The Activity Manager supports activity recording, retrieval, searching, category filtering, individual activity lookup, removal, and clearing. Activity information is stored locally in `data/activity_history.json`. The manager retains a maximum of 300 activity entries and uses temporary-file writing followed by file replacement when saving activity data.

The Activity Center provides a dedicated interface for reviewing recorded events. Users can search activity history, filter entries by category, inspect individual activity details, remove selected entries, and clear the complete history. Activity updates are communicated through signals so the interface can respond when records change.

System Activity Center is integrated into the main desktop environment through its application registration, desktop shortcut, dock shortcut, dashboard access, and startup application mapping. It is also included in the updated Application Launcher and Universal Search application lists.

The current implementation focuses on Novux application and notification activity. Recording every system event, including all Windows events and additional resource monitoring events, remains outside the current implementation. Runtime testing is still required to verify activity recording, JSON persistence, filtering, notification integration, and desktop integration.

The System Information application has been expanded to combine information retrieved through Python with additional information supplied by the Novux Java Engine. Its existing operating-system, processor, physical memory, storage, network, device, and system uptime sections remain available. The application also includes refresh and Copy Report controls.

The new Java Engine section requests information from the existing Java backend through the Java Engine Manager already initialized by the desktop. It displays the engine name and version, operating-system details, architecture, Java version, runtime version, vendor, available processor count, JVM memory usage, maximum JVM memory, Java engine uptime, and system load average when supported.

The Java response is associated with the original request using a unique request identifier. This helps ensure that the System Information application only processes the response intended for its current request. The Java Engine section is also included in the copied system report.

The physical RAM information continues to come from the Python `psutil` implementation. JVM memory information represents the memory used by the Java Virtual Machine and should not be interpreted as the computer's total physical RAM. Some Java runtime information, such as system load average, may not be supported on Windows. The Java `system_info` command and Python–Java communication have passed their integration tests. Runtime verification of the updated System Information application interface remains pending.

The System Power Menu adds a dedicated power interface accessible from the desktop's top panel. It provides options for simulated locking and sleep behavior, restarting Novux, and shutting down the Novux application. Confirmation dialogs are included for restart and shutdown actions. These features are designed to manage the Novux application and do not directly control Windows power states.

The Desktop Widget Center introduces a separate interface for viewing frequently needed information. It includes a digital clock, date display, CPU usage, RAM usage, storage usage, system information, and system uptime. Resource information is refreshed automatically, with an additional manual refresh option. The module uses the Novux visual style and is awaiting integration into the main desktop interface and runtime testing.

Performance History expands the system monitoring capabilities of Novux by providing a visual record of recent CPU, memory, and disk usage. It collects resource readings and displays them through performance charts. The application also calculates minimum, maximum, and average usage statistics for the collected readings. Users can pause or resume monitoring and clear the current history. The module currently keeps a limited number of readings in memory and does not save historical data between application sessions. It is connected to the Novux desktop application management system and Application Launcher. Runtime testing is still required.

System Resource Alerts adds a dedicated utility for monitoring CPU, RAM, and disk utilization against configurable warning thresholds. The initial thresholds are set to 85% for CPU usage, 85% for memory usage, and 90% for disk usage. The application can generate automatic notifications when monitored resources reach their configured thresholds. Users can enable or disable automatic notifications, and a per-resource cooldown helps reduce repeated alerts. Threshold preferences are stored through the shared Settings Manager, while warning notifications are sent through the existing Notification Manager.

Resource Alerts is connected to the main desktop application management system. The desktop includes its application registration, desktop shortcut, dock shortcut, dashboard access, and startup application mapping. The module is intended to complement System Monitor and Performance History: System Monitor displays current system information, Performance History records recent resource usage, and Resource Alerts focuses on threshold-based warnings. Runtime testing is still required to verify resource readings, saved settings, notification behavior, and integration with the desktop.

The Storage Analyzer expands Novux's system utilities by providing an overview of available drives and their storage utilization. Users can select folders to scan, view their total size, count files and folders, identify the largest files, and inspect a folder size breakdown. Folder scanning is handled by a background worker to help keep the interface responsive. The storage scan worker has been optimized to keep only the 15 largest files using a min-heap, report progress periodically, skip symbolic links and inaccessible paths, and check for interruption requests during traversal. The worker-side interruption support still needs to be connected to the Storage Analyzer interface before users can cancel scans directly.

The Startup Manager introduces a read-only way to inspect applications configured to launch with Windows. It reads selected Windows Run registry locations and the current user's and all users' Startup folders. Users can search through the detected entries, inspect their sources and commands, and open the location of Startup Folder entries. It does not modify registry values or disable startup applications. Runtime testing is still required.

The Security Center is a Novux module designed to provide an overview of selected Windows security information. It retrieves Microsoft Defender antivirus and real-time protection status and checks the enabled state of available Windows Firewall profiles using PowerShell. The information is displayed through separate status cards, allowing users to review reported protection settings from within the Novux desktop.

Security Center also provides recommendations when selected protection features are disabled or their status cannot be confirmed. It includes shortcuts to Windows Security, firewall-related security settings, and Windows Update settings. A Microsoft Defender Quick Scan option allows users to request a Quick Scan through PowerShell after confirming the action. When the command completes successfully, Security Center sends a notification through the existing Notification Manager using the Security category.

Security Center is connected to the main desktop application window management system, desktop shortcuts, Application Launcher, and Universal Search. It also has its own QSS styling for its cards, labels, recommendations, and action buttons.

Security Center is an informational interface and does not replace Microsoft Defender or Windows Security. Its Windows Update card currently provides access to Windows Update settings rather than reporting live update status. The firewall shortcut opens Windows security settings rather than a dedicated firewall configuration page. Runtime testing is still required to confirm the accuracy of the retrieved information, the availability of PowerShell commands, and Quick Scan behavior.

The Network Manager introduces a utility for viewing network interface information and system-wide network traffic counters. It uses `psutil` to retrieve network statistics and provides information about transmitted and received data. It is connected to the desktop application management system, Application Launcher, and Universal Search. Its counters should be understood as system-wide information rather than per-application network usage. Runtime testing is still required.

The Network Monitor expands the networking tools available in Novux. It displays current system-wide upload and download rates, cumulative sent and received data, and information about available network interfaces. It uses `psutil` network counters and a timer to refresh the displayed information automatically. A manual refresh control is also available. Network Monitor is connected to the desktop, Application Launcher, and Universal Search, and includes dedicated QSS styling. It does not provide per-application network usage. Runtime testing is still required.

The Calendar and Scheduler introduces a local event management application. It provides functionality for creating, displaying, and removing saved events. Event information is stored locally in JSON format. It is connected to the desktop, Application Launcher, and Universal Search. More advanced features such as reminders, recurring events, and calendar synchronization remain possible future improvements.

The System Cleanup module introduces a utility for scanning temporary files and reviewing potential cleanup candidates. It uses background processing for scanning and includes path checks intended to restrict cleanup operations to the configured temporary directory. Users should review files before deleting them. The module is connected to the desktop, Application Launcher, and Universal Search. Runtime testing is required before relying on its cleanup operations.

The Backup Manager introduces a local backup utility that creates compressed ZIP archives from selected folders. It uses background processing for backup creation and stores generated archives in the project's `backups` directory. It is connected to the desktop, Application Launcher, and Universal Search. The current implementation is intended for basic folder backups and does not yet provide a complete automated backup and recovery system.

Backup History complements Backup Manager by providing a separate interface for reviewing existing ZIP archives in the local `backups` directory. It displays archive names, sizes, and modification dates, and allows users to inspect the contents of selected archives. Users can refresh the archive list, open the backup directory, and delete selected archives after confirmation. The deletion operation uses resolved-path checks to help restrict removal to the configured backup directory. Backup History is connected to the desktop, Application Launcher, and Universal Search and includes dedicated QSS styling. It currently does not restore or extract backups. Runtime testing is still required.

Novux also includes productivity applications such as Notes, Clipboard Manager, and Task Manager. Notes provides local note creation, editing, searching, and deletion with JSON persistence. Clipboard Manager maintains a limited local history of copied text and provides capture controls and entry management. Task Manager supports task creation, editing, deletion, priority levels, due dates, completion tracking, filtering, and search. These applications use local data files to preserve their information between sessions.

### Hybrid Python and Java Architecture

Novux has begun transitioning from a Python-only desktop application into a hybrid Python and Java architecture. This approach preserves the existing Python desktop environment while introducing a separate Java backend for future core system services.

Python remains responsible for the PySide6 graphical interface, desktop window management, and the existing application modules. Java 25 provides a separate backend process that can receive commands and return structured responses.

The Java engine is organized as a Maven project under `java-engine/`. Its initial implementation includes a main entry point, command handler, and response helper. Jackson Databind is used for JSON processing, while the Maven Shade Plugin packages the application and its dependencies into an executable JAR.

Communication between Python and Java uses a JSON Lines protocol. Each request is sent as a JSON object on a separate line, and each response is returned as a JSON object on a separate line. The protocol uses request identifiers so that responses can be associated with their originating requests.

The Python integration is handled by `core/java_engine_manager.py`. It uses PySide6 `QProcess` to start the Java engine, send JSON requests, read responses, and monitor process errors. Standard output is reserved for structured JSON responses, while standard error is handled separately for engine messages.

The main desktop initializes the Java Engine Manager and starts the backend during application startup. A Java engine status indicator is displayed in the top panel. The desktop periodically sends health-check requests and updates the status according to the responses received. When Novux closes, the desktop requests a graceful shutdown of the Java process and waits for it to stop.

The initial Java engine supports `ping`, `health_check`, `version`, and `system_info` commands. These commands have been tested manually and through the Python integration test script. The Python–Java connection test passed, and the desktop was confirmed to launch with the Java engine status reporting a healthy connection.

The `system_info` command expands the Java engine beyond basic connection and version checks. It retrieves information about the operating system, Java runtime, processor availability, JVM memory, engine uptime, and system load average when supported. The Python System Information application can request this information through the Java Engine Manager and display it alongside the existing Python system information.

The initial Java integration establishes the communication and process-management foundation. It does not yet replace the existing Python implementations of System Monitor, System Information, System Diagnostics, or other desktop utilities. The next development stage will gradually introduce additional Java-based core services and connect them to the existing Python interface.

### Java Backend Development Roadmap

The Java backend will be expanded gradually while maintaining compatibility with the existing Novux desktop.

**Stage 1 — Java Engine Foundation**
- Create the Maven project.
- Configure Java 25.
- Implement the Java engine entry point.
- Implement JSON request and response handling.
- Add initial commands for ping, health checking, and version information.
- Build the executable JAR.

**Stage 2 — Python Integration**
- Create the Python Java Engine Manager.
- Start the Java process through `QProcess`.
- Implement JSON Lines communication.
- Parse responses and handle errors.
- Verify Python–Java communication through a test script.

**Stage 3 — Desktop Integration**
- Initialize the Java engine from the main desktop.
- Display Java engine status in the top panel.
- Add periodic health monitoring.
- Handle engine startup and shutdown with the desktop lifecycle.

**Stage 4 — Java Core Services**
- Expand the Java command handler to support additional backend operations.
- Implement the Java `system_info` command.
- Connect Java system information requests to the Python desktop.
- Display Java runtime and JVM information in the existing System Information application.
- Begin moving selected system information and diagnostic responsibilities into Java.
- Introduce centralized backend logging and service management.

**Stage 5 — Advanced Backend Expansion**
- Expand system diagnostics.
- Introduce additional background service management.
- Investigate update management and package management functionality.
- Expand hardware information capabilities.
- Improve backend security, error handling, and process reliability.

*Note: These roadmap items describe planned development. They should not be treated as completed features until their implementations and tests are finished.*

The desktop has been updated to accommodate the expanded application list. The latest desktop changes update application registration, application identifiers, startup application mapping, and integration with the desktop window management system. Existing application windows can be reused through their identifiers, and selected applications are opened through the centralized desktop application-opening mechanism.

The latest desktop update also integrates System Resource Alerts. It registers the application and provides access through the desktop shortcut, dock, and dashboard, and includes the application in the startup application mapping. The Resource Alerts module uses the existing Settings Manager and Notification Manager rather than introducing separate settings and notification systems.

The latest desktop update also integrates System Activity Center. It initializes the Activity Manager, connects notification events from the Notification Manager to the activity recording system, and registers the Activity Center as an application that can be opened through the desktop. It also provides desktop shortcut, dock, dashboard, and startup application access. Application opening and closing events are recorded through the desktop application management system. The activity history is stored separately from notification history in `data/activity_history.json`.

The Application Launcher has been updated to include the expanded collection of Novux applications, including System Activity Center. It uses application identifiers that correspond to the desktop's registered application entries. Application selections are passed to the desktop using those identifiers, allowing the desktop to handle application creation and window management.

Universal Search has also been updated to include System Activity Center in its searchable application list. It continues to provide application, file, folder, and supported settings search through the desktop interface. File searching uses a background worker to help keep the desktop responsive.

The stylesheet has been expanded with additional styling rules for the Application Launcher, Universal Search, and newer application modules. These additions follow the existing Novux dark interface, using navy backgrounds, cyan accents, and consistent application controls. Some selectors may require adjustment to match the actual object names used by individual modules.

The Java engine has now been integrated into the Novux desktop. The Java backend is built through Maven and packaged as an executable JAR. The Python Java Engine Manager starts and manages the process through `QProcess`, communicates using JSON Lines, and handles responses and process errors. The desktop includes a Java engine status indicator and periodic health checks. The Python–Java connection test passed, and the desktop was confirmed to display the engine as healthy.

The Java engine has also been expanded with a `system_info` command. The command returns operating-system details, Java runtime information, processor availability, JVM memory statistics, engine uptime, and system load average when supported. The command was tested through the Java engine and the Python integration test script alongside the existing `ping`, `health_check`, and `version` commands.

The System Information application has been updated in code to receive the existing Java Engine Manager from the desktop. It requests Java system information using the shared backend process, matches the response through its request identifier, and displays the returned information in a dedicated Java Engine section. The Copy Report functionality has also been extended to include this section. Separate runtime verification of the updated System Information interface remains pending.

Novux remains under active development, with further work focused on integrating new desktop features, expanding Java backend services, testing existing modules, improving application interactions, refining the visual design, and expanding the functionality of the desktop environment.

**Current verified Java milestone:** Java engine foundation, Maven packaging, JSON Lines communication, Python integration, desktop integration, engine health monitoring, and the Java `system_info` command have been implemented and tested. The updated System Information application integration has been implemented in code and still requires runtime verification. Additional backend services remain part of the ongoing development roadmap.
