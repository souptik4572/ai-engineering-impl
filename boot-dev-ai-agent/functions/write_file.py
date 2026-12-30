import os
from functions.utils import resolve_path


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        target_file = resolve_path(working_directory, file_path)
        if target_file is None:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, 'w') as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Unable to write to file "{file_path}". Reason: {str(e)}'
