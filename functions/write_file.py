import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name = "write_file",
    description = "Overwrite file with new content",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        properties = {
            "file_path" : types.Schema(
                type = types.Type.STRING,
                description = "Directory path to a file, relative to the working directory",
            ),
            "content" : types.Schema(
                type = types.Type.STRING,
                description = "Data to be written to target file"
            ),
        },
        required = ["file_path", "content"],
    ),
)

def write_file(working_directory,file_path,content):
    absolute_path = os.path.abspath(working_directory)
    tar_path = os.path.normpath(os.path.join(absolute_path,file_path))
    commonpath = os.path.commonpath([absolute_path,tar_path])

    os.makedirs(os.path.dirname(tar_path),exist_ok=True)
    if commonpath != absolute_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(tar_path):
        return f'Error: File is a directory: "{file_path}"'

    try:
        with open(tar_path, 'w') as file_object:
            try:
                file_object.write(content)
            except Exception as e:
                return f'Error: Could not write to file: {e}'
    except FileNotFoundError:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    except PermissionError:
        return f'Error: Permission denied: "{file_path}"'
    except Exception as e:
        return f'Error: Could not write to file: {e}'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'