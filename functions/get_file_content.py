import os
from config import CHARACTER_LIMIT

def get_file_content(working_directory, file_path):
  try:
    # if file_path is not in working directory, return an error
    abs_working_dir = os.path.abspath(working_directory)
    print(f'abs_working_dir: {abs_working_dir}')
    target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
    print(f'target_file: {target_file}')
    if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    # if file_path is not a file, return an error
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    # read the file and return the content as a string
    # only read the first CHARACTER_LIMIT (10000) characters in case the file is too large
    with open(target_file, 'r') as file:
    
      content = file.read(CHARACTER_LIMIT)
      if file.read(1):
        return f'{content}[...File "{file_path}" truncated at {CHARACTER_LIMIT} characters]'
    return content
  except Exception as e:
    return f'Error reading file "{file_path}": {e}'