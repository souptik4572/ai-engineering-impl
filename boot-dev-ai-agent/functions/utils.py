import os


def resolve_path(working_directory: str, path: str) -> str | None:
    """Return the absolute form of path, or None if it is outside working_directory."""
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, path))
    if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
        return None
    return target_path
