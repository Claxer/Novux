import os
import shutil


class FileOperations:

    @staticmethod
    def create_folder(directory, name):
        path = os.path.join(directory, name)
        os.mkdir(path)
        return path

    @staticmethod
    def create_file(directory, name):
        path = os.path.join(directory, name)

        with open(path, "x", encoding="utf-8") as file:
            file.write("")

        return path

    @staticmethod
    def rename(path, new_name):
        directory = os.path.dirname(path)
        new_path = os.path.join(directory, new_name)

        if os.path.exists(new_path):
            raise FileExistsError("An item with that name already exists.")

        os.rename(path, new_path)
        return new_path

    @staticmethod
    def copy(path, destination):
        name = os.path.basename(path)
        new_path = os.path.join(destination, name)

        if os.path.exists(new_path):
            raise FileExistsError("An item with that name already exists.")

        if os.path.isdir(path):
            shutil.copytree(path, new_path)
        else:
            shutil.copy2(path, new_path)

        return new_path

    @staticmethod
    def move(path, destination):
        name = os.path.basename(path)
        new_path = os.path.join(destination, name)

        if os.path.exists(new_path):
            raise FileExistsError("An item with that name already exists.")

        if os.path.isdir(path):
            source = os.path.abspath(path)
            target = os.path.abspath(destination)

            if os.path.commonpath([source, target]) == source:
                raise ValueError(
                    "A folder cannot be moved into itself or one of its subfolders."
                )

        return shutil.move(path, new_path)

    @staticmethod
    def delete(path):
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
