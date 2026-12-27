import os


def find_files(root_directory, search_term):

    results = []
    search_term = search_term.casefold()

    for current_root, directories, files in os.walk(
        root_directory,
        onerror=lambda error: None
    ):

        directories[:] = [
            directory
            for directory in directories
            if not os.path.islink(
                os.path.join(current_root, directory)
            )
        ]

        for name in directories + files:

            if search_term in name.casefold():
                results.append(
                    os.path.join(current_root, name)
                )

    return results
