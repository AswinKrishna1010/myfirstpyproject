import os
import shutil
from datetime import datetime

# -------- SET THE FOLDER YOU WANT TO ORGANIZE -------- #
FOLDER_PATH = r"C:\Users\YourName\Downloads"

# -------- FILE TYPE CATEGORIES (use your extended version here) -------- #
FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".tiff", ".svg", ".ico", ".jfif", ".heic"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".flv", ".wmv", ".webm", ".m4v"],
    "Music": [".mp3", ".wav", ".aac", ".flac", ".m4a", ".ogg"],
    "Documents": [".pdf", ".docx", ".doc", ".pptx", ".xlsx", ".xls", ".csv", ".txt", ".rtf", ".odt"],
    "Programming": [".py", ".js", ".java", ".c", ".cpp", ".html", ".css", ".php", ".ts", ".go", ".swift", ".kt"],
    "Compressed": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
    "Executables": [".exe", ".msi", ".apk", ".bat", ".jar"],
    "Design_Files": [".psd", ".ai", ".xd", ".fig", ".sketch"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2"],
    "CAD_Files": [".stl", ".obj", ".step", ".dwg"],
    "Torrents": [".torrent"],
    "Data_Files": [".json", ".xml", ".yaml", ".pickle"],
}

# -------- LOGGING FUNCTION -------- #
def log_action(message):
    log_file = os.path.join(FOLDER_PATH, "organizer_log.txt")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] {message}\n")

    print(message)


# -------- ORGANIZER LOGIC -------- #
def organize_folder(path):
    if not os.path.exists(path):
        print("❌ Folder does not exist:", path)
        return

    log_action("----- Organizer started -----")

    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        # Skip folders and the log file itself
        if os.path.isdir(file_path) or filename == "organizer_log.txt":
            continue

        file_ext = os.path.splitext(filename)[1].lower()

        moved = False

        for folder_name, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                target_folder = os.path.join(path, folder_name)
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(file_path, target_folder)
                log_action(f"Moved: {filename} ---> {folder_name}/")
                moved = True
                break

        if not moved:
            other_folder = os.path.join(path, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(file_path, other_folder)
            log_action(f"Moved: {filename} ---> Others/")

    log_action("----- Organizer finished -----\n")


# -------- RUN THE ORGANIZER -------- #
organize_folder(FOLDER_PATH)