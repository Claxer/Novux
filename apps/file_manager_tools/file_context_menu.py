from PySide6.QtWidgets import QMenu


def show_context_menu(parent, position, path, callbacks):

    menu = QMenu(parent)

    open_action = menu.addAction("Open")
    menu.addSeparator()

    rename_action = menu.addAction("Rename")
    copy_action = menu.addAction("Copy")
    cut_action = menu.addAction("Cut")
    menu.addSeparator()

    properties_action = menu.addAction("Properties")
    menu.addSeparator()

    delete_action = menu.addAction("Delete")

    selected_action = menu.exec(position)

    if selected_action == open_action:
        callbacks["open"]()

    elif selected_action == rename_action:
        callbacks["rename"]()

    elif selected_action == copy_action:
        callbacks["copy"]()

    elif selected_action == cut_action:
        callbacks["cut"]()

    elif selected_action == properties_action:
        callbacks["properties"]()

    elif selected_action == delete_action:
        callbacks["delete"]()
