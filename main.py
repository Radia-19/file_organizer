import os
import shutil

# Folder to organize
source_folder = 'test_files'

# File type mapping
file_types = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'Videos': ['.mp4', '.mkv', '.mov'],
    'Music': ['.mp3', '.wav'],
    'Archives': ['.zip', '.rar'],
    'Scripts': ['.py', '.js', '.html', '.css']
}

# Create folders if they don't exist
for folder in file_types.keys():
    os.makedirs(os.path.join(source_folder, folder), exist_ok=True)

# Go through all files in the source folder
for filename in os.listdir(source_folder):
    filepath = os.path.join(source_folder, filename)
    if os.path.isfile(filepath):
        _, ext = os.path.splitext(filename)
        moved = False
        for folder, extensions in file_types.items():
            if ext.lower() in extensions:
                shutil.move(filepath, os.path.join(source_folder, folder, filename))
                print(f"Moved: {filename} → {folder}/")
                moved = True
                break
        if not moved:
            print(f"Skipped: {filename} (unknown type)")

print("\n✅ Organization complete!")
