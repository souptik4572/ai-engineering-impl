import os
from config import MAX_CHARS
from functions.utils import resolve_path


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        target_file = resolve_path(working_directory, file_path)
        if target_file is None:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, 'r') as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f'Error: Unable to read file "{file_path}". Reason: {str(e)}'
