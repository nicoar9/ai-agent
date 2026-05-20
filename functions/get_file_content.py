import os

from config import MAX_CHARS

from google.genai import types


get_file_content_schema = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    working_directory_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
    is_file = os.path.isfile(target_file)
    valid_target_dir = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
    
    if valid_target_dir == False:
        error = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        print(error)
        return error
    
    if is_file == False:
        error = f'Error: File not found or is not a regular file: "{file_path}"'
        print(error)
        return error
    try:
        with open(target_file, encoding="utf-8") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
              content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        error = f'Error: {e}'
        print(error)
        return error
   

    