import os
from google.genai import types


write_file_schema = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    working_directory_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
    valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
    
    if valid_target_file == False:
        error = f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        print(error)
        return error
    
    if os.path.isdir(target_file) == True:
        error = f'Error: Cannot write to "{file_path}" as it is a directory'
        print(error)
        return error
    
    os.makedirs(os.path.dirname(target_file), exist_ok=True)
    try:
        with open(target_file, 'w', encoding="utf-8") as f:
            f.write(content)
            success_string = f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            print(success_string)
            return success_string
    except Exception as e:
        error = f'Error: {e}'
        print(error)
        return error
    
        # files = os.listdir(target_dir)
        # print_helper(files, target_dir)
    
