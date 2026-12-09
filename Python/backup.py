import os
import shutil
import sys
from datetime import datetime


def backup_files(source_dir: str, dest_dir: str) -> None:
    """
    Copies all files from source_dir to dest_dir.
    Appends a timestamp to the filename if a file with the same name already exists in dest_dir.
    """
    # 1. Validate source and destination directories
    if not os.path.exists(source_dir):
        print(f"Error: Source directory '{source_dir}' does not exist.")
        sys.exit(1)

    if not os.path.isdir(source_dir):
        print(f"Error: Source path '{source_dir}' is not a directory.")
        sys.exit(1)

    if not os.path.exists(dest_dir):
        print(f"Error: Destination directory '{dest_dir}' does not exist.")
        sys.exit(1)

    if not os.path.isdir(dest_dir):
        print(f"Error: Destination path '{dest_dir}' is not a directory.")
        sys.exit(1)

    # 2. Iterate through items in source directory and copy files
    try:
        items = os.listdir(source_dir)
        if not items:
            print(f"No files found in '{source_dir}' to back up.")
            return

        copied_count = 0
        for item_name in items:
            source_path = os.path.join(source_dir, item_name)

            # Only back up regular files (skip subdirectories)
            if not os.path.isfile(source_path):
                continue

            dest_path = os.path.join(dest_dir, item_name)

            # 3. Append timestamp if filename already exists in destination
            if os.path.exists(dest_path):
                name, ext = os.path.splitext(item_name)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                new_filename = f"{name}_{timestamp}{ext}"
                dest_path = os.path.join(dest_dir, new_filename)

            shutil.copy2(source_path, dest_path)
            print(f"Backed up: '{item_name}' -> '{dest_path}'")
            copied_count += 1

        print(f"\nBackup complete! {copied_count} file(s) copied successfully.")

    except PermissionError as e:
        print(f"Permission error during backup: {e}")
        sys.exit(1)
    except OSError as e:
        print(f"OS error during backup: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Ensure both source and destination arguments are provided
    if len(sys.argv) != 3:
        print("Usage: python3 backup.py <source_directory> <destination_directory>")
        sys.exit(1)

    source_directory = sys.argv[1]
    destination_directory = sys.argv[2]

    backup_files(source_directory, destination_directory)
