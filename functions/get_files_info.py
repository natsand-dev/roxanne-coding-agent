import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
	name = "get_files_info",
	description = "Lists files in a specified directory relative to the working directory, providing file size and directory status",
	parameters = types.Schema(
		type = types.Type.OBJECT,
		properties = {
			"directory" : types.Schema(
				type = types.Type.STRING,
				description = "Directory path to list files from, relative to the working directory (default is the working directory itself)",
			),
		},
	)
)

def get_files_info(working_directory,directory="."):

	absolute_path = os.path.abspath(working_directory)
	tar_dir = os.path.normpath(os.path.join(absolute_path,directory))
	commonpath = os.path.commonpath([absolute_path,tar_dir])

	if commonpath != absolute_path:
		return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
	if os.path.isdir(tar_dir)==False:
		return f'Error: "{directory}" is not a directory'

	dir_internals = os.listdir(tar_dir)
	file_info_list = []
	for file in dir_internals:
		filepath = os.path.join(tar_dir,file)
		file_info_list.append(f'- {file}: file_size={os.path.getsize(filepath)}, is_dir={os.path.isdir(filepath)}')
	return '\n'.join(file_info_list)
