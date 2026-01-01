import os
import shutil

def file_organizer(path):
    files = os.listdir(path)

    for file in files:
        if os.path.isfile(os.path.join(path, file)):
            extension = file.split(".")[-1]

            folder = extension.upper() + "_Files"
            folder_path = os.path.join(path, folder)

            if not os.path.exists(folder_path):
                os.makedirs(folder_path)

            shutil.move(os.path.join(path, file),
                        os.path.join(folder_path, file))

    print("✔ Files organized successfully!")

# Example usage
folder_path = input("Enter folder path to organize: ")
file_organizer(folder_path)
