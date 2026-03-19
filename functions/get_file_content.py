import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads up to MAX_CHARS characters from a specified file within the working directory. The file path is relative.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
               description="Relative path to the file within the working directory to read its content."
            )
        }
    )
)

def get_file_content(working_directory, file_path):

    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))

        is_valid_file = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory

        if not is_valid_file:
            return f'Error: cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r") as f:
            content = f.read(MAX_CHARS)

            if f.read(1):
                content += f'[... File "{file_path}" truncated at {MAX_CHARS} characters]'

            return content
        
    except Exception as e:
        return f'Error reading file path: "{file_path}": {e}'