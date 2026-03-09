import os
from google.genai import types
from config import *

schema_get_file_content = types.FunctionDeclaration(
    name = "get_file_contents",
    description = "Opens and reads the content of a target file",
    parameters = types.Schema(
        type = types.Type.OBJECT,
        properties = {
            "file_path" : types.Schema(
                type = types.Type.STRING,
                description = "Directory path to a file, relative to the working directory",
            ),
        },
        required = ["file_path"],
    ),
)

def get_file_content(working_directory,file_path):

    absolute_path = os.path.abspath(working_directory)
    tar_path = os.path.normpath(os.path.join(absolute_path,file_path))
    commonpath = os.path.commonpath([absolute_path,tar_path])

    if commonpath != absolute_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(tar_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    if os.path.isfile(tar_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(tar_path) as file_object:
            try:
                file_text = file_object.read(READ_LIMIT)
                overflow = file_object.read(1)
                if len(overflow) > 0:
                    file_text += f'[...File "{file_path}" truncated at {READ_LIMIT} characters]'
            except Exception as e:
                return f'Error: Could not read file: {e}'
    except FileNotFoundError:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    except PermissionError:
        return f'Error: Permission denied: "{file_path}"'
    except Exception as e:
        return f'Error: Could not open file: {e}'

    return file_text
