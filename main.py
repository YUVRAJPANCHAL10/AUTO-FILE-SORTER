import os
import shutil
download_folder = r"C:\Users\ADMIN\Downloads"
files = os.listdir(download_folder)
file_types = {
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".rtf",
        ".odt", ".xls", ".xlsx", ".ppt", ".pptx",
        ".csv", ".epub"
    ],

    "Images": [
        ".png", ".jpg", ".jpeg", ".gif", ".webp",
        ".bmp", ".svg", ".ico", ".tiff", ".heic"
    ],

    "Videos": [
        ".mp4", ".mkv", ".mov", ".avi", ".wmv",
        ".flv", ".webm", ".mpeg", ".mpg", ".3gp"
    ],

    "Audio": [
        ".mp3", ".wav", ".flac", ".m4a", ".aac",
        ".ogg", ".wma", ".opus"
    ],

    "Archives": [
        ".zip", ".rar", ".7z", ".tar", ".gz",
        ".bz2", ".xz"
    ],

    "Code": [
        ".py", ".js", ".html", ".css", ".json",
        ".java", ".cpp", ".c", ".h", ".cs",
        ".php", ".ts", ".jsx", ".tsx", ".sql",
        ".ipynb", ".xml", ".yaml", ".yml"
    ],

    "Installers": [
        ".exe", ".msi", ".msix", ".appx", ".deb",
        ".rpm", ".apk", ".bat", ".cmd", ".ps1"
    ],

    "Disk Images": [
        ".iso", ".img", ".dmg", ".vhd", ".vhdx"
    ],

    "Fonts": [
        ".ttf", ".otf", ".woff", ".woff2"
    ],

    "Shortcuts": [
        ".lnk", ".url"
    ],

    "Torrents": [
        ".torrent"
    ],

    "Design": [
        ".psd", ".ai", ".sketch", ".fig", ".blend",
        ".obj", ".stl", ".fbx"
    ],

    "Backups": [
        ".bak", ".old", ".backup"
    ],

    "Databases": [
        ".db", ".sqlite", ".sqlite3"
    ],

    "Other Files": [
        ".log", ".ini", ".cfg", ".conf", ".dat",
        ".tmp"
    ]
}


for folder in file_types:
    folder_path = os.path.join(download_folder, folder)
    os.makedirs(folder_path , exist_ok=True)



for file in files:
    source_path = os.path.join(download_folder, file)
    if not os.path.isfile(source_path):
        continue
    name, extension = os.path.splitext(file)
    extension = extension.lower()

    for folder, extensions in file_types.items():
        if extension in extensions:
            destination_folder = os.path.join(download_folder , folder)
            shutil.move(source_path , destination_folder)
            break




