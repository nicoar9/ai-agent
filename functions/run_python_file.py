import os
import subprocess
from google.genai import types


run_python_file_schema = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to execute",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="Arguments to pass to the Python file",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    working_directory_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
    valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
    
    if valid_target_file == False:
        error = f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        print(error)
        return error
    
    if os.path.isfile(target_file) == False:
        error = f'Error: "{file_path}" does not exist or is not a regular file'
        print(error)
        return error
    if target_file.endswith(".py") == False:
        error = f'Error: "{file_path}" is not a Python file'
        print(error)
        return error
    print(f"Running {target_file}")
    command = ["python", target_file]
    if args:
        command.extend(args)
    
    try:
        process = subprocess.run(command, capture_output=True, text=True, timeout=30.0)
        final_output = ''
        if process.returncode != 0:
            failed_string = f"Process exited with code {process.returncode}"
            final_output += failed_string
        
        if process.stdout == "" and process.stderr == "":
            final_output += "No output produced"
        elif process.stdout == "" and process.stderr != "":
            final_output += f"STDERR:\n{process.stderr}"
        elif process.stdout != "" and process.stderr == "":
            final_output += f"STDOUT:\n{process.stdout}"
        
        print(final_output)
        return final_output
    except Exception as e:
        error = f'Error: {e}'
        print(error)
        return error
  
        
        
        
  