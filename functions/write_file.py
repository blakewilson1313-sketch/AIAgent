import os
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_path_working = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abs_path_working, file_path))
    valid_target_dir = os.path.commonpath([abs_path_working, target_file]) == abs_path_working
    try:
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to {file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_file),exist_ok=True)
        with open(target_file,"w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the content to the given file path in the working directory, returns errors or the length of charaters written to the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file path given",
            ),
        },
    ),
)