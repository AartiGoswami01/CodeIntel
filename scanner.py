
import os
from config import (
    supported_extensions,
    ignored_dirs,
    ignored_files,
    max_file_size
)


def is_supported(file):
    return (
        file.lower().endswith(supported_extensions)
        and file.lower() not in ignored_files
    )


def read_file(file_path):
    try:
        if os.path.islink(file_path):
            return None

        if os.path.getsize(file_path) > max_file_size:
            print("Skipping large file:", file_path)
            return None

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    except (OSError, UnicodeError) as e:
        print("Error reading file:", e)
        return None


def scan_repository(path):
    repository_data = []

    for root, dirs, files in os.walk(path):

        dirs[:] = [
            d for d in dirs
            if d.lower() not in ignored_dirs
        ]

        for file in files:
            if is_supported(file):
                file_path = os.path.join(root, file)

                content = read_file(file_path)

                if content is not None:
                    file_data = {
                        "filename": file,
                        "path": file_path,
                        "content": content
                    }

                    repository_data.append(file_data)

    return repository_data
