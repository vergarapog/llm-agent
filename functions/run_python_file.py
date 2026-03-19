import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file located within a specified working directory and returns its output, error messages, or execution status.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
         properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the Python file to execute within the working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python script."
            )
        },
    )
)

def run_python_file(working_directory, file_path, args=None):

    try:
        abs_working_directory = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_working_directory, file_path))

        is_valid_path = os.path.commonpath([abs_working_directory, target_path]) == abs_working_directory

        if not is_valid_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        is_file = os.path.isfile(target_path)

        if not is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]

        if args:
            command.extend(args)

        res = subprocess.run(command, cwd=abs_working_directory, capture_output=True, text=True, timeout=30)

        if not res.returncode == 0:
            return f'Process exited with code {res.returncode}'
        
        if not res.stdout and not res.stderr:
            return "No output produced"
        
        return f"STDOUT: {res.stdout}\nSTDERR: {res.stderr}"
        
        
    except Exception as e:
        return f'Error running file path: "{file_path}": {e}'