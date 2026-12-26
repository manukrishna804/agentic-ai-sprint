from pathlib import Path


class FileSystemTool:
    def directory_exists(self, relative_path):

        directory_path = self._get_safe_path(
            relative_path
        )

        return directory_path.is_dir()

    def __init__(self):

        self.workspace = (
            Path(__file__).resolve()
            .parents[2] / "workspace" / "user_project"
        )

        self.workspace.mkdir(
            parents=True,
            exist_ok=True
        )

    def _get_safe_path(self, relative_path):

        target = (
            self.workspace / relative_path
        ).resolve()

        if not target.is_relative_to(self.workspace.resolve()):
            raise PermissionError(
                "Access outside workspace is not allowed."
            )

        return target

    def list_files(self):

        files = []

        for file in self.workspace.rglob("*"):

            if file.is_file():

                files.append(
                    str(file.relative_to(self.workspace))
                )

        return files

    def read_file(self, relative_path):

        file_path = self._get_safe_path(
            relative_path
        )

        if not file_path.is_file():

            raise FileNotFoundError(
                f"File not found: {relative_path}"
            )

        return file_path.read_text(
            encoding="utf-8"
        )

    def write_file(self, relative_path, content):

        file_path = self._get_safe_path(
            relative_path
        )

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path.write_text(
            content,
            encoding="utf-8"
        )

        return f"Successfully wrote: {relative_path}"

    def file_exists(self, relative_path):

        file_path = self._get_safe_path(
            relative_path
        )

        return file_path.is_file()