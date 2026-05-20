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
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)



def get_files_info(working_directory, directory="."):
    if directory == '.':
        print(f"Result for current directory:")
    else:
        print(f"Result for '{directory}' directory:")
    working_directory_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_directory_abs, directory))
    valid_target_dir = os.path.commonpath([working_directory_abs, target_dir]) == working_directory_abs
    
    if valid_target_dir == False:
        error = f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        print(error)
        return error
    
    if os.path.isdir(working_directory + '/' + directory) == False:
        error = f'Error: "{directory}" is not a directory'
        print(error)
        return error
    
    files = os.listdir(target_dir)
    print_helper(files, target_dir)
    


def print_helper(files, target_dir):
    for file in files:
        size_in_bytes = os.path.getsize(target_dir + "/" + file)
        is_dir = os.path.isdir(target_dir + "/" + file)
        try:
            print(f"- {file}: file_size={size_in_bytes} bytes, is_dir={is_dir}")
        except Exception as e:
            print(f"Error: {e}")