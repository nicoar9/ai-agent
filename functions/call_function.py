from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.write_file import write_file_schema
from functions.get_file_content import get_file_content_schema
from functions.run_python_file import run_python_file_schema

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, write_file_schema, get_file_content_schema, run_python_file_schema],
)