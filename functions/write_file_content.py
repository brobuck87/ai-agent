import os

def write_file_content(working_directory, file_path, content):
  try:
    # if file_path is not in working directory, return an error
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abs_working_dir, file_path))
    if os.path.commonpath([abs_working_dir, target_file]) != abs_working_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(file_path):
        return f'Error: "Cannot write to "{file_path}" as it is a directory'
    # Make sure all parent directories of file_path exist
    parent_dir = os.path.dirname(target_file)
    if not os.path.exists(parent_dir):
        os.makedirs(parent_dir, exist_ok=True)
    with open(target_file, 'w') as file:
      file.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
  except Exception as e:
    return f'Error writing to file "{file_path}": {e}'