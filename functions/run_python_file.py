import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_path_working = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path_working, file_path))
        valid_target_dir = os.path.commonpath([abs_path_working, target_file]) == abs_path_working
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args is not None:
            command.extend(args)
        CompletedProcess = subprocess.run(command, cwd=abs_path_working, capture_output=True, text=True, timeout=30,)
        output = []
        if CompletedProcess.returncode != 0:
            output.append(f'Process exited with code {CompletedProcess.returncode}')
        if CompletedProcess.stdout == "" and CompletedProcess.stderr == "":
            output.append(f'No output produced')
        if CompletedProcess.stdout:
            output.append(f'STDOUT: {CompletedProcess.stdout}')
        if CompletedProcess.stderr:
            output.append(f'STDERR: {CompletedProcess.stderr}')
        return "\n".join(output)

    except Exception as e:
        return f'Error: executing Python file: {e}'
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Write the content to the given file path in the working directory, returns errors or the length of charaters written to the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the python file, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="The arguments to run in the python file path if given",
            ),
        },
    ),
)