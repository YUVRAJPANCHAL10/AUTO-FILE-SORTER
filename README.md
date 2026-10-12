# Python Auto File Sorter 📂

A beginner-friendly Python automation project that organizes files in your Downloads folder into categorized folders based on their file extensions.

Built to practice Python file handling and automation using the built-in `os` and `shutil` modules.

## ✨ Features

- **Automatic File Sorting:** Moves files into appropriate folders based on their extensions.
- **Multiple Categories:** Supports documents, images, videos, audio, archives, code, installers, disk images, fonts, shortcuts, design files, databases, backups, and more.
- **Automatic Folder Creation:** Creates category folders if they don't already exist.
- **Case-Insensitive Matching:** Recognizes extensions regardless of capitalization.
- **Directory Protection:** Skips folders instead of attempting to move them as files.
- **Customizable Categories:** Easily add new file extensions or create additional categories.

## 🛠️ Built With

- Python
- `os` — File and directory operations
- `shutil` — Moving files between folders

## 📁 How It Works

1. Reads the files in the specified Downloads folder.
2. Defines file categories and their supported extensions using a Python dictionary.
3. Creates the necessary category folders.
4. Checks each item and identifies its file extension.
5. Moves matching files into their corresponding folders.
6. Leaves files with unrecognized extensions in the original location.

## 📂 Example Folder Structure

```text
Downloads/
├── Documents/
├── Images/
├── Videos/
├── Audio/
├── Archives/
├── Code/
├── Installers/
├── Disk Images/
├── Fonts/
├── Shortcuts/
├── Design/
├── Databases/
└── Other Files/
```

The folders are created automatically when the program runs.

## ▶️ Getting Started

### Requirements

- Python 3 installed on your computer.
- No external Python packages required.

### Configuration

Open the Python file and set `download_folder` to the directory you want to organize.

Example for Windows:

```python
download_folder = r"C:\Users\YourUsername\Downloads"
```

Replace `YourUsername` with your Windows username.

### Run the Project

Open a terminal in the project directory and execute:

```bash
python main.py
```

Replace `main.py` with your Python filename if it is different.

## ⚠️ Important Notes

- Test the program on a sample folder before using it on important files.
- Files are moved, not copied.
- Review the file categories before running the script.
- Only run installers and scripts from sources you trust.
- Files with unsupported extensions remain in the original folder.

## 🎯 Learning Goals

This project helped me practice:

- Python dictionaries and lists
- `for` loops and conditional statements
- File extensions and path handling
- Creating directories with `os.makedirs()`
- Checking files with `os.path.isfile()`
- Moving files with `shutil.move()`
- Automating a real-world task

## 🚀 Future Improvements

- Add a report showing which files were moved.
- Add a fallback category for unknown file types.
- Allow users to choose a folder to organize.
- Add logging and error handling.
- Build a graphical user interface.

## 👨‍💻 Author

Created as a hands-on Python learning project to explore file handling and automation.
---

**Made with ❤️, fueled by pure dedication to programming, and driven by the ambition to build something extraordinary.**

*Always be ambitious. Always keep building.* 🚀
