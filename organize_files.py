import os
import shutil
from datetime import datetime

# Paths relative to your "Cam Features" directory
input_folder = "./cam copy"          # Raw dash cam files
output_folder = "./organized_clips"  # Folder for organized files

# Create output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Organize files by date and rename
for filename in os.listdir(input_folder):
    file_path = os.path.join(input_folder, filename)

    # Skip directories
    if os.path.isdir(file_path):
        continue

    # Ensure it's a video file (you can adjust extensions as needed)
    if not filename.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
        continue

    # Get file modification time
    mod_time = os.path.getmtime(file_path)
    date_time = datetime.fromtimestamp(mod_time)
    date_folder = date_time.strftime("%Y-%m-%d")
    time_str = date_time.strftime("%H-%M-%S")

    # Create folder for the date
    date_folder_path = os.path.join(output_folder, date_folder)
    if not os.path.exists(date_folder_path):
        os.makedirs(date_folder_path)

    # Create a new filename with timestamp
    new_filename = f"{date_time.strftime('%Y%m%d_%H%M%S')}_{filename}"
    new_file_path = os.path.join(date_folder_path, new_filename)

    # Move and rename file
    shutil.move(file_path, new_file_path)

print("Files organized by date and renamed with timestamps!")
