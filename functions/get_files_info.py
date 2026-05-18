import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_path_working = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path_working, directory))
    valid_target_dir = os.path.commonpath([abs_path_working, target_dir]) == abs_path_working
    file_string = ""
    try:
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'    
        dir_list = os.listdir(target_dir)
        for item in dir_list:
            item_size = os.path.getsize(f"{target_dir}/{item}")
            is_dir = os.path.isdir(f"{target_dir}/{item}")
            file_string += f"- {item}: file_size={item_size} bytes, is_dir={is_dir}\n"
        return file_string[:-1]
    except Exception as e:
        return f"Error: {e}" 

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)