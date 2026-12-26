import zipfile

from datetime import datetime

from backend.tools.filesystem_tool import FileSystemTool
from backend.tools.terminal_tool import TerminalTool

from backend.tools.website_generator import generate_website
from backend.tools.website_validator import validate_website
from backend.tools.website_host import start_website
from backend.tools.browser_launcher import open_website


class WorkflowExecutor:

    def __init__(self, user_request=""):

        self.fs = FileSystemTool()
        self.terminal = TerminalTool()
        self.workspace = self.fs.workspace

        self.user_request = user_request

    # ==========================================
    # EXISTING PROJECT OPERATIONS
    # ==========================================

    def inspect_project(self):

        files = self.fs.list_files()

        return {
            "success": True,
            "files": files,
            "file_count": len(files)
        }

    def validate_project(self):

        main_exists = self.fs.file_exists("main.py")
        requirements_exists = self.fs.file_exists("requirements.txt")

        return {
            "success": main_exists and requirements_exists,
            "main.py": main_exists,
            "requirements.txt": requirements_exists
        }

    def install_dependencies(self):

        if not self.fs.file_exists("requirements.txt"):

            return {
                "success": False,
                "error": "requirements.txt not found"
            }

        return self.terminal.execute([
            "pip",
            "install",
            "-r",
            "requirements.txt"
        ])

    def run_tests(self):

        if not self.fs.directory_exists("tests"):

            return {
                "success": False,
                "error": "Tests directory not found"
            }

        return self.terminal.execute([
            "pytest",
            "-v"
        ])

    def generate_report(self, results):

        report = f"""
# DurableOps Project Preparation Report

Generated: {datetime.now().isoformat()}

## Project Information

Project Path: {self.workspace}

## Execution Results

"""

        for name, result in results.items():

            report += f"\n### {name}\n"
            report += f"\nSuccess: {result.get('success', False)}\n"

            if "stdout" in result:
                report += f"\nOutput:\n{result['stdout']}\n"

            if "stderr" in result:
                report += f"\nErrors:\n{result['stderr']}\n"

        report_path = self.workspace / "deployment_report.md"

        report_path.write_text(
            report,
            encoding="utf-8"
        )

        return {
            "success": True,
            "report_path": str(report_path)
        }

    def package_project(self):

        output_dir = self.workspace.parent / "outputs"
        output_dir.mkdir(parents=True, exist_ok=True)

        zip_path = output_dir / "project_package.zip"

        with zipfile.ZipFile(
            zip_path,
            "w",
            zipfile.ZIP_DEFLATED
        ) as archive:

            for file in self.workspace.rglob("*"):

                if file.is_file():

                    archive.write(
                        file,
                        file.relative_to(self.workspace)
                    )

        return {
            "success": True,
            "package_path": str(zip_path)
        }

    # ==========================================
    # WEBSITE GENERATION OPERATIONS
    # ==========================================

    def generate_website(self, execution_id):

        if not self.user_request.strip():

            raise ValueError("Website generation prompt is empty.")

        result = generate_website(
            prompt=self.user_request,
            execution_id=execution_id
        )

        return {
            "success": True,
            **result
        }

    def validate_website(self, execution_id):

        result = validate_website(execution_id)

        return {
            "success": True,
            **result
        }

    def start_website(self, execution_id):

        result = start_website(execution_id)

        return {
            "success": True,
            **result
        }

    def open_website(self, url):

        result = open_website(url)

        return {
            "success": True,
            **result
        }

    # ==========================================
    # ACTION EXECUTION ROUTER
    # ==========================================

    def execute_action(
        self,
        action,
        previous_results,
        execution_id=None
    ):

        website_operations = {
            "generate_website",
            "validate_website",
            "start_website",
            "open_website"
        }

        if action in website_operations and not execution_id:

            raise ValueError(
                "Execution ID is required for website operations."
            )

        operations = {

            # Website workflow
            "generate_website": lambda: self.generate_website(
                execution_id
            ),

            "validate_website": lambda: self.validate_website(
                execution_id
            ),

            "start_website": lambda: self.start_website(
                execution_id
            ),

            "open_website": lambda: self.open_website(
                previous_results["start_website"]["url"]
            ),

            # Existing project workflow
            "inspect_project": self.inspect_project,
            "validate_project": self.validate_project,
            "install_dependencies": self.install_dependencies,
            "run_tests": self.run_tests,

            "generate_report": lambda: self.generate_report(
                previous_results
            ),

            "package_project": self.package_project
        }

        if action not in operations:

            raise ValueError(
                f"Unsupported operation: {action}"
            )

        result = operations[action]()

        return result