import os
import shutil

# Get the folder where this script is located
base_folder = os.path.dirname(os.path.abspath(__file__))

# Set the TestFiles folder path
test_folder = os.path.join(base_folder, "TestFiles")

print("Test folder path:", test_folder)

# Define file categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".txt", ".docx"],
    "Python": [".py"]
}

# Check whether the folder exists
if not os.path.isdir(test_folder):
    print("TestFiles folder not found. Please create it next to this script.")
else:
    moved_count = 0

    for file_name in os.listdir(test_folder):
        file_path = os.path.join(test_folder, file_name)

        # Skip folders
        if not os.path.isfile(file_path):
            continue

        # Get the file extension
        extension = os.path.splitext(file_name)[1].lower()

        # Find the category
        category = "Others"
        for folder_name, extensions in file_types.items():
            if extension in extensions:
                category = folder_name
                break

        # Create the destination folder
        destination_folder = os.path.join(test_folder, category)
        os.makedirs(destination_folder, exist_ok=True)

        # Avoid overwriting a file with the same name
        destination_path = os.path.join(destination_folder, file_name)
        if os.path.exists(destination_path):
            print(f"Skipped {file_name}: already exists in {category}")
            continue

        # Move the file
        shutil.move(file_path, destination_path)
        print(f"Moved {file_name} to {category}")
        moved_count += 1

    if moved_count == 0:
        print("No files were moved.")
    else:
        print(f"Done. {moved_count} file(s) organized.")