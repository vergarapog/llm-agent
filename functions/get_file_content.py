import os
from ..config import MAX_CHARS

def get_file_content(working_directory, file_path):

    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))

        is_valid_file = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory

        if not is_valid_file:
            f'Error: cannot read "{file_path}" as it is outside the permitted working direcory'

        if not os.path.isfile(target_file):
            f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r") as f:
            return f.read(MAX_CHARS)
        
    except Exception as e:
        return f'Error reading file path: "{file_path}": {e}'