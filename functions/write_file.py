import os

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
    
    files = os.listdir(target_dir)
    print_helper(files, target_dir)
    
