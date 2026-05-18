import os
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_path_working = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abs_path_working, file_path))
    valid_target_dir = os.path.commonpath([abs_path_working, target_file]) == abs_path_working
    MAX_CHARS = 10000
    try:
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_file, "r") as f:
            content_string = f.read(MAX_CHARS)
            if f.read(1) == "":
                content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content_string
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists content in a specified file_path in the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
