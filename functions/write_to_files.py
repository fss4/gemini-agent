import os

def write_file(working_directory, file_path, content):
    try:
        pwd_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(pwd_abs,file_path))
        valid_target_dir = os.path.commonpath([pwd_abs,target_file]) == pwd_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        #dirname is here so that a directory is passed to the makedirs method and not a path to a file
        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        with open(target_file,'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Something went wrong while attempting to write file contents: {e}'