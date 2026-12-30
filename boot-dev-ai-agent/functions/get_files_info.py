import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath(
            [working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        target_dir_abs = os.path.abspath(target_dir)
        if not os.path.isdir(target_dir_abs):
            return f'Error: "{directory}" is not a directory'

        files_info = []
        for name in sorted(os.listdir(target_dir_abs)):
            item_path = os.path.join(target_dir_abs, name)
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            files_info.append(
                f"- {name}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(files_info)
    except Exception as e:
        return f'Error: An unexpected error occurred while listing the directory: {str(e)}'
