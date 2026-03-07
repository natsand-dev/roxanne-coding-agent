import os
import subprocess
from config import *

def run_python_file(working_directory,file_path,args=None):
    absolute_path = os.path.abspath(working_directory)
    tar_path = os.path.normpath(os.path.join(absolute_path,file_path))
    commonpath = os.path.commonpath([absolute_path,tar_path])

    if commonpath != absolute_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if (os.path.exists(tar_path) and os.path.isfile(tar_path)) == False:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if file_path.endswith('.py') == False:
        return f'Error: "{file_path}" is not a Python file'

    command = ['python', tar_path]
    if args is not None:
        command.extend(args)
    
    try:
        with open(tar_path) as file_object:
            try:
                exit_string = ''
                process = subprocess.run(command, stdin=file_object, capture_output=True, timeout=TIME_LIMIT, text=True)
                if process.returncode != 0:
                    exit_string = f'Process exited with code {process.returncode}. '
                if process.stdout == None and process.stderr == None:
                    exit_string += 'No output produced. '
                else:
                    exit_string += f'STDOUT: {process.stdout} STDERR: {process.stderr}'
                return exit_string
            except Exception as e:
                return f"Error: executing Python file: {e}"
    except Exception as e:
        return f'Error: Invalid filepath: {e}'