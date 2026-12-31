import os

from functions.utils import resolve_path
from openai.types.chat import ChatCompletionToolUnionParam


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        target_dir = resolve_path(working_directory, directory)
        if target_dir is None:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        files_info = []
        for name in sorted(os.listdir(target_dir)):
            item_path = os.path.join(target_dir, name)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            files_info.append(
                f"- {name}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(files_info)
    except Exception as e:
        return f'Error: An unexpected error occurred while listing the directory: {str(e)}'


schema_get_files_info: ChatCompletionToolUnionParam = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
