import os
import subprocess

from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        pwd_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(pwd_abs,file_path))
        valid_target_dir = os.path.commonpath([pwd_abs,target_file]) == pwd_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        elif not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
            
        elif not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        #args input for subprocess.run() is an ordered list of arguments
        command = ["python", target_file]
        if args != None:
            command.extend(args)
        #cwd tells the process what directory to run from, capture_output makes sure stdout and stderr are captured,
        #text makes sure the output is in text and not bytes, and timeout sets a 30s delay on process creation to avoid the agent
        #spamming the terminal
        result = subprocess.run(command, cwd=working_directory, capture_output=True,text=True,timeout=30)
        output = ''
        if result.returncode != 0:
            output += f'Process exited with code {result.returncode}\n'
        if result.stdout == None or result.stderr == None:
            output += f'No output produced\n'
        else:
            output += f'STDOUT: {result.stdout}\n'
            output += f'STDERR: {result.stderr}'
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description=f"Runs the .py file in at the designated relative file_path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A relative path to the .py file that one wishes to run.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional command line arguments to be passed to the python function.",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
    ),
)