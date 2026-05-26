# Automated File Organizer (Python)

A smart CLI automation tool built using Python that scans a directory and automatically sorts cluttered files into dedicated categorized folders based on their file extensions.

This project focuses on **system automation**, file system manipulation, and efficient directory routing using Python's standard libraries.


## How It Works

The script scans the directory it is placed in, extracts file extensions, and seamlessly maps them to respective categories:
*  **Images:** `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`
*  **Documents:** `.pdf`, `.docx`, `.txt`, `.xlsx`
*  **Audio:** `.mp3`, `.wav`, `.aac`
*  **Videos:** `.mp4`, `.avi`, `.mkv`
*  **Archives:** `.zip`, `.rar`, `.tar.gz`
*  **Applications:** `.exe`, `.msi`, `.apk`
*  **Others:** Any miscellaneous format that doesn't fit the predefined types.


## Key Technical Implementations
* **Dynamic Path Handling:** Utilizes `os.getcwd()` to automatically detect the current working directory.
* **Smart Filtering:** Built-in safeguards to completely skip sorting target directories and prevent the automation script (`main.py`) from moving itself.
* **File Management:** Uses `shutil.move()` for cross-directory file transfers and handles untracked extensions securely via a fallback `Others` folder routing.
* **Case-Insensitive Mapping:** Standardizes extensions to lower-case handling (`.lower()`) to prevent execution exceptions.


## How To Run Locally

1. **Setup:** Place the `main.py` file inside the cluttered folder you want to organize.
2. **Execution:** Open your terminal in that directory and run:
   ```bash
   python main.py
