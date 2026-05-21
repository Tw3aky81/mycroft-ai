import os

from google.genai import types

from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets a file in a specified directory relative to the working directory, providing the content of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get the content from , relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)


def get_file_content(working_directory, file_path):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        valid_target_file = (
            os.path.commonpath([abs_working_dir, target_file_path]) == abs_working_dir
        )

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path) as f:
            contents = f.read(MAX_CHARS)
            if f.read(1):
                contents += (
                    f'[... File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

        return contents

    except Exception as e:
        return f"Error: getting file content: {e}"
