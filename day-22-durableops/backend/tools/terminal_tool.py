import subprocess
import sys

from pathlib import Path


class TerminalTool:

    def __init__(self):

        self.workspace = (
            Path(__file__).resolve()
            .parents[2] / "workspace" / "user_project"
        )

        self.allowed_commands = {
            "python",
            "pytest",
            "pip"
        }

    def execute(self, command: list, timeout: int = 60):

        if not command:
            raise ValueError("Command cannot be empty")

        executable = command[0].lower()

        if executable == "python":
            command[0] = sys.executable

        elif executable not in self.allowed_commands:
            raise PermissionError(
                f"Command not allowed: {executable}"
            )

        if executable == "pip":
            command = [
                sys.executable,
                "-m",
                "pip",
                *command[1:]
            ]

        try:

            result = subprocess.run(
                command,
                cwd=self.workspace,
                capture_output=True,
                text=True,
                timeout=timeout,
                shell=False
            )

            return {
                "success": result.returncode == 0,
                "return_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "command": command
            }

        except subprocess.TimeoutExpired:

            return {
                "success": False,
                "return_code": -1,
                "stdout": "",
                "stderr": "Command execution timed out",
                "command": command
            }