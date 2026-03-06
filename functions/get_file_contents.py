import os
from config import *

def get_file_content(working_directory,filepath):

    absolute_path = os.path.abspath(working_directory)
    tar_path = os.path.normpath(os.path.join(absolute_path,filepath))
    commonpath = os.path.commonpath([absolute_path,tar_path])

    if commonpath != absolute_path:
        return f'Error: Cannot read "{filepath}" as it is outside the permitted working directory'
    if os.path.exists(tar_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    if os.path.isfile(tar_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'

    file_object = open(tar_path)
    file_text = file_object.read(READ_LIMIT)
    overflow = file_object.read(1)

    if len(overflow) > 0:
        file_text += f'[...File "{filepath}" truncated at {READ_LIMIT} characters]'

    return file_text
