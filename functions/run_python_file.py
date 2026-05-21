import os
import subprocess

from google.genai import types

RUN_PYTHON_TIMEOUT = 30


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with the given file path, relative to the working directory and optionally some arguments the python file expects to be passed in",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the python file, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional argument that is to be passed to the Python file",
                ),
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        completed_process = subprocess.run(
            command,
            cwd=working_directory,
            capture_output=True,
            timeout=RUN_PYTHON_TIMEOUT,
            text=True,
        )

        subprocess_result = ""
        if completed_process.returncode > 0:
            subprocess_result += (
                f"Process exited with code {completed_process.returncode}"
            )
        if len(completed_process.stdout) == 0 and len(completed_process.stderr) == 0:
            subprocess_result += "No output produced"
        else:
            if len(completed_process.stdout) > 0:
                subprocess_result += f"STDOUT: {completed_process.stdout}"
            if len(completed_process.stderr):
                subprocess_result += f"STDERR: {completed_process.stderr}"

        return subprocess_result

    except Exception as e:
        return f"Error: executing Python file: {e}"
