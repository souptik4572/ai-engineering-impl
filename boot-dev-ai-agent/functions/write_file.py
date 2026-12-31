import os
from functions.utils import resolve_path
from openai.types.chat import ChatCompletionToolUnionParam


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


schema_write_file: ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specified file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write into the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
