import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)"
            )
        }
    )
)

def get_files_info(working_directory, directory="."):
    if not directory:
        return f'Error: "{directory}" is not a directory'

    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: cannot list "{directory}" as it is outside the permitted working directory'
    
    dirItems = os.listdir(target_dir)
    
    print("Results for current directory:")
    for i in dirItems:

        sizeOfItem = os.path.getsize(os.path.abspath(os.path.join(target_dir, i)))
        isItemDir = os.path.isdir(os.path.abspath(os.path.join(target_dir, i)))

        print(f'{i}: file_size:={sizeOfItem} bytes, is_dir={isItemDir}')