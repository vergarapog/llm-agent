import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
   name="write_file",
    description="Writes the given content to a file at the specified relative path within the working directory. Creates parent directories if they do not exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
          properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the file within the working directory where content will be written."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write into the file."
            )
        },
    )
)

def write_file(working_directory, file_path, content):
    try:
         abs_working_directory = os.path.abspath(working_directory)
         target_file = os.path.normpath(os.path.join(abs_working_directory, file_path))

         is_valid_file = os.path.commonpath([abs_working_directory, target_file]) == abs_working_directory

         if not is_valid_file:
              return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
         
         if os.path.isdir(target_file):
              return f'Error: Cannot write to "{file_path}" as it is a directory'
         
         os.makedirs(os.path.dirname(target_file), exist_ok=True)

         with open(target_file, "w") as f:
              f.write(content)

         return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error writing file path: "{file_path}": {e}'