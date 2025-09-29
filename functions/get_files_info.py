import os
from google.genai import types
def get_files_info(working_directory, directory="."):
    path = os.path.join(working_directory, directory)


    abs_work = os.path.abspath(working_directory)
    abs_path = os.path.abspath(path)


    if not abs_path.startswith(abs_work):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'


    if not os.path.isdir(abs_path):
        return f'Error: "{directory}" is not a directory'


    try:
        entries = os.listdir(abs_path)
        lines = []
        for name in entries:
            full = os.path.join(abs_path, name)
            size = os.path.getsize(full)
            is_dir = os.path.isdir(full)
            lines.append(f"- {name}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"
    


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
