import os
import shutil

def move_files_from_list(source_dir, dest_dir, filename_list_path):
    """
    Moves files from a source directory to a destination directory
    if a part of their filenames matches an entry in a text file.

    Args:
        source_dir (str): The path to the directory containing the files.
        dest_dir (str): The path to the destination directory.
        filename_list_path (str): The path to the text file containing the
                                  list of filename parts to match, one per line.
    """
    # --- Step 1: Validate directory paths ---
    # Check if the source directory exists.
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory not found at '{source_dir}'")
        return

    # Check if the destination directory exists. If not, create it.
    if not os.path.exists(dest_dir):
        print(f"Destination directory '{dest_dir}' does not exist. Creating it...")
        os.makedirs(dest_dir)

    # --- Step 2: Read filename parts from the text file ---
    filenames_to_match = set()
    try:
        with open(filename_list_path, 'r') as file:
            # Read each line, strip whitespace, and add to the set.
            # Using a set provides fast lookups and handles duplicates.
            filenames_to_match = {line.strip() for line in file if line.strip()}
        print(f"Successfully read {len(filenames_to_match)} filename parts from '{filename_list_path}'.")
    except FileNotFoundError:
        print(f"Error: Filename list file not found at '{filename_list_path}'")
        return

    # --- Step 3: Iterate through source directory and move matching files ---
    # os.walk() is used to go through all files in the source_dir and its subfolders.
    found_count = 0
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            # New Logic: Check if any part of the filename from our list
            # is a substring of the current file's name.
            for filename_part in filenames_to_match:
                if filename_part in file:
                    source_path = os.path.join(root, file)
                    dest_path = os.path.join(dest_dir, file)

                    # Avoid overwriting a file in the destination if it already exists.
                    # You can change this behavior if needed.
                    if os.path.exists(dest_path):
                        print(f"Skipping '{file}': A file with the same name already exists in the destination.")
                        continue

                    try:
                        # shutil.move() handles the file move operation,
                        # including from a different drive.
                        shutil.move(source_path, dest_path)
                        print(f"Moved '{file}' from '{root}' to '{dest_dir}'.")
                        found_count += 1
                        # Break the inner loop once a match is found for a file.
                        break
                    except Exception as e:
                        print(f"Error moving '{file}': {e}")

    print(f"\nCompleted! Moved {found_count} files.")
    print(f"Total filename parts to match: {len(filenames_to_match)}")

    # Optional: Check if all files from the list were found and moved.
    if found_count < len(filenames_to_match):
        # Note: This check is less reliable with substring matching, as one part
        # could match multiple files. It's more of a general guide.
        print("\nNote: Not all filename parts from your list may have been found in the source directories.")


# --- Example Usage ---
# Make sure to change these paths to match your directories and file!
if __name__ == "__main__":
    SOURCE_DIRECTORY = r"C:\Users\leezh\Documents\Aug-25"
    DESTINATION_DIRECTORY = r"C:\Users\leezh\Documents\Aug-25\filtered"
    FILENAME_LIST_FILE ="Invoices.txt"

    move_files_from_list(SOURCE_DIRECTORY, DESTINATION_DIRECTORY, FILENAME_LIST_FILE)

