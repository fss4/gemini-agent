import os
import sys
sys.path.append(os.path.abspath('.'))

from google.genai import types

from config import *

def get_file_content(working_directory, file_path):
    try:
        pwd_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(pwd_abs,file_path))
        valid_target_dir = os.path.commonpath([pwd_abs,target_file]) == pwd_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(target_file) as f:
            out = f.read(MAX_CHARS)
            if f.read(1):
                out += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return out
    except Exception as e:
        return f'Error: Something went wrong while obtaining file contents: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads the first {MAX_CHARS} characters in a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A relative path to the file whose content one wishes to read.",
            ),
        },
    ),
)