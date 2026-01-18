import os
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".txt", ".docx"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"]
}

def get_folder(ext):
    for folder, exts in FILE_TYPES.items():
        if ext.lower() in exts:
            return folder
    return "Others"

def organize(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist")
        return

    for item in os.listdir(folder_path):
        item_path = os.path.join(folder_path, item)

        if os.path.isfile(item_path):
            _, ext = os.path.splitext(item)
            folder = get_folder(ext)

            target_folder = os.path.join(folder_path, folder)
            os.makedirs(target_folder, exist_ok=True)

            shutil.move(item_path, os.path.join(target_folder, item))
            print(f"Moved: {item}")

if __name__ == "__main__":
    path = input("Enter folder path to organize: ")
    organize(path)
