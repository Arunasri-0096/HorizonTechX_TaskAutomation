
import os
import shutil

print("===== JPG FILE ORGANIZER =====")

source_folder = input("Enter source folder path: ")
destination_folder = input("Enter destination folder path: ")

if not os.path.isdir(source_folder):
    print("Source folder does not exist!")

else:
    os.makedirs(destination_folder, exist_ok=True)

    moved_count = 0

    for filename in os.listdir(source_folder):
        if filename.lower().endswith(".jpg"):

            source_path = os.path.join(source_folder, filename)
            destination_path = os.path.join(destination_folder, filename)

            if os.path.isfile(source_path):
                shutil.move(source_path, destination_path)
                print(filename, "moved successfully!")
                moved_count += 1

    print("\nTotal JPG files moved:", moved_count)
    print("Task completed successfully!")
