import os
import shutil
from datetime import datetime


class FileManager:

    def create_file(
        self,
        file_path,
        content=""
    ):
        try:

            with open(
                file_path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(content)

            return {
                "success": True,
                "message": f"File created: {file_path}"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def read_file(
        self,
        file_path
    ):
        try:

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

            return {
                "success": True,
                "content": content
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def append_to_file(
        self,
        file_path,
        content
    ):
        try:

            with open(
                file_path,
                "a",
                encoding="utf-8"
            ) as file:

                file.write(content)

            return {
                "success": True,
                "message": "Content appended successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def delete_file(
        self,
        file_path
    ):
        try:

            if os.path.exists(file_path):

                os.remove(file_path)

                return {
                    "success": True,
                    "message": "File deleted successfully"
                }

            return {
                "success": False,
                "error": "File not found"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def create_folder(
        self,
        folder_path
    ):
        try:

            os.makedirs(
                folder_path,
                exist_ok=True
            )

            return {
                "success": True,
                "message": "Folder created successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def delete_folder(
        self,
        folder_path
    ):
        try:

            shutil.rmtree(folder_path)

            return {
                "success": True,
                "message": "Folder deleted successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def rename(
        self,
        old_path,
        new_path
    ):
        try:

            os.rename(
                old_path,
                new_path
            )

            return {
                "success": True,
                "message": "Renamed successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def move(
        self,
        source,
        destination
    ):
        try:

            shutil.move(
                source,
                destination
            )

            return {
                "success": True,
                "message": "Moved successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def copy(
        self,
        source,
        destination
    ):
        try:

            if os.path.isdir(source):

                shutil.copytree(
                    source,
                    destination,
                    dirs_exist_ok=True
                )

            else:

                shutil.copy2(
                    source,
                    destination
                )

            return {
                "success": True,
                "message": "Copied successfully"
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def list_files(
        self,
        directory
    ):
        try:

            files = os.listdir(directory)

            return {
                "success": True,
                "files": files
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def search_files(
        self,
        directory,
        keyword
    ):
        matches = []

        try:

            for root, dirs, files in os.walk(
                directory
            ):

                for file in files:

                    if keyword.lower() in file.lower():

                        matches.append(
                            os.path.join(
                                root,
                                file
                            )
                        )

            return {
                "success": True,
                "results": matches
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }

    def file_info(
        self,
        file_path
    ):
        try:

            stats = os.stat(file_path)

            return {
                "success": True,
                "name": os.path.basename(file_path),
                "size_bytes": stats.st_size,
                "created": datetime.fromtimestamp(
                    stats.st_ctime
                ).strftime("%Y-%m-%d %H:%M:%S"),
                "modified": datetime.fromtimestamp(
                    stats.st_mtime
                ).strftime("%Y-%m-%d %H:%M:%S")
            }

        except Exception as e:

            return {
                "success": False,
                "error": str(e)
            }