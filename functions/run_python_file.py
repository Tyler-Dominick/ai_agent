import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_file_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_file_path, file_path))
        # Will be True or False
        valid_target_file = os.path.commonpath([absolute_file_path, target_file]) == absolute_file_path
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]

        if args is not None:
                command.extend(args)

        sp = subprocess.run(command, capture_output=True, timeout=30, text=True, cwd=absolute_file_path)

        output_string = ""
        if sp.returncode != 0:
            output_string += f"Process exited with code {sp.returncode}\n"
        if sp.stdout == "" and sp.stderr == "":
            output_string += "No output produced"
        else:
            output_string += f"STDOUT: {sp.stdout}\n"
            output_string += f"STDERR: {sp.stderr}"
        
        return output_string

        
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to run file from, relative to the working directory (default is the working directory itself)", 
            ),
            "args": types.Schema(
                type=types.Type.ARRAY, 
                description="list of args",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="argument"
                )
            )

        },
    ),
)