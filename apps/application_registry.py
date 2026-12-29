APPLICATIONS = [
    {
        "id": "home",
        "name": "Dashboard",
        "description": "View your desktop overview and system information.",
        "category": "System",
        "icon": "⌂",
    },
    {
        "id": "files",
        "name": "File Manager",
        "description": "Browse and manage your files and folders.",
        "category": "Productivity",
        "icon": "▤",
    },
    {
        "id": "terminal",
        "name": "Terminal",
        "description": "Run commands and interact with your system.",
        "category": "System",
        "icon": ">_",
    },
    {
        "id": "processes",
        "name": "Process Manager",
        "description": "Inspect and manage running processes.",
        "category": "System",
        "icon": "▥",
    },
    {
        "id": "monitor",
        "name": "System Monitor",
        "description": "Monitor CPU, memory, disk, and system activity.",
        "category": "System",
        "icon": "◉",
    },
    {
        "id": "performance_history",
        "name": "Performance History",
        "description": "Review historical system performance.",
        "category": "System",
        "icon": "⌁",
    },
    {
        "id": "resource_alerts",
        "name": "Resource Alerts",
        "description": "Monitor system resource warnings.",
        "category": "System",
        "icon": "!",
    },
    {
        "id": "system_diagnostics",
        "name": "System Diagnostics",
        "description": "Run system checks and inspect diagnostic results.",
        "category": "System",
        "icon": "✓",
    },
    {
        "id": "system_info",
        "name": "System Information",
        "description": "View hardware, operating system, and device details.",
        "category": "System",
        "icon": "ⓘ",
    },
    {
        "id": "security",
        "name": "Security Center",
        "description": "Access Novux security information and tools.",
        "category": "Security",
        "icon": "◇",
    },
    {
        "id": "settings",
        "name": "Settings",
        "description": "Configure your Novux desktop environment.",
        "category": "System",
        "icon": "⚙",
    },
    {
        "id": "quick_settings",
        "name": "Quick Settings",
        "description": "Access frequently used system controls.",
        "category": "System",
        "icon": "☷",
    },
    {
        "id": "notifications",
        "name": "Notification Center",
        "description": "View and manage system notifications.",
        "category": "Productivity",
        "icon": "♢",
    },
    {
        "id": "storage",
        "name": "Storage Analyzer",
        "description": "Inspect disk usage and storage distribution.",
        "category": "System",
        "icon": "▣",
    },
    {
        "id": "startup",
        "name": "Startup Manager",
        "description": "Review applications configured to start automatically.",
        "category": "System",
        "icon": "↗",
    },
    {
        "id": "notes",
        "name": "Notes",
        "description": "Create and manage personal notes.",
        "category": "Productivity",
        "icon": "✎",
    },
    {
        "id": "clipboard",
        "name": "Clipboard Manager",
        "description": "Review your clipboard history.",
        "category": "Productivity",
        "icon": "▧",
    },
    {
        "id": "tasks",
        "name": "Task Manager",
        "description": "Organize and track your tasks.",
        "category": "Productivity",
        "icon": "☑",
    },
    {
        "id": "network",
        "name": "Network Manager",
        "description": "View and manage network settings.",
        "category": "Network",
        "icon": "⌘",
    },
    {
        "id": "network_monitor",
        "name": "Network Monitor",
        "description": "Inspect network activity and traffic.",
        "category": "Network",
        "icon": "⌁",
    },
    {
        "id": "calendar",
        "name": "Calendar",
        "description": "View schedules and manage calendar events.",
        "category": "Productivity",
        "icon": "▦",
    },
    {
        "id": "cleanup",
        "name": "System Cleanup",
        "description": "Find and remove unnecessary files.",
        "category": "System",
        "icon": "✧",
    },
    {
        "id": "backup",
        "name": "Backup Manager",
        "description": "Create and manage system backups.",
        "category": "System",
        "icon": "◫",
    },
    {
        "id": "backup_history",
        "name": "Backup History",
        "description": "Review previous backup records.",
        "category": "System",
        "icon": "◷",
    },
    {
        "id": "activity_center",
        "name": "Activity Center",
        "description": "Review recent system and application activity.",
        "category": "System",
        "icon": "◌",
    },
    {
        "id": "universal_search",
        "name": "Universal Search",
        "description": "Search for applications, files, and settings.",
        "category": "Productivity",
        "icon": "⌕",
    },
    {
        "id": "launcher",
        "name": "Application Launcher",
        "description": "Browse and launch installed Novux applications.",
        "category": "System",
        "icon": "▦",
    },
    {
        "id": "app_center",
        "name": "Novux App Center",
        "description": "Discover and manage applications available in Novux.",
        "category": "System",
        "icon": "▤",
    },
]


def get_applications():
    """Return the complete application catalogue."""
    return [application.copy() for application in APPLICATIONS]


def get_application(app_id):
    """Find an application using its unique ID."""
    for application in APPLICATIONS:
        if application["id"] == app_id:
            return application.copy()

    return None


def get_categories():
    """Return the available application categories."""
    return sorted({
        application["category"]
        for application in APPLICATIONS
    })


def search_applications(query="", category="All"):
    """Search applications by name, description, or category."""
    query = query.strip().lower()
    results = []

    for application in APPLICATIONS:
        if category != "All" and application["category"] != category:
            continue

        searchable_text = " ".join([
            application["name"],
            application["description"],
            application["category"],
            application["id"],
        ]).lower()

        if query and query not in searchable_text:
            continue

        results.append(application.copy())

    return results
