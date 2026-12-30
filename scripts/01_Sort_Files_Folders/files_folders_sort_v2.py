import os
import shutil
import pathlib
from datetime import datetime
import re

LINE_CLEAR = '\x1b[2K'
LINE_UP = '\033[1A'

today = datetime.today().date() 

today = today.strftime("%m%d%Y")

timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

drive = "C:"
# drive = "D:"

# D:\Z_Downloads_Copy\07192026
# C:\Users\khani\Downloads
folder_path = "/Users/khani/Downloads/"
# folder_path = "/Z_Downloads_Copy/Downloads_Test/"

c_path = os.path.join(drive, folder_path)

archive_folder = f"downloads_archive_{today}"

folder_pattern = r"downloads_archive_\d{8}"

if not os.path.exists(c_path + archive_folder):
    print("path does not exist, creating archive folder")
    os.mkdir(c_path + archive_folder)

# Need a Dictionary to match folder with file extension
dirs_map = {
    "Android Files" : ".apk",
    "Disk Images Files" : ".iso",
    "MP3 Files" : ".mp3",
    "Word Files": ".docx",
    "PDF Files": ".pdf",
    "PPT Files": ".pptx",
    "Text Files": ".txt",
    "JSON Files": ".json",
    "Software": [".exe", ".msi", ".msix",".dll"],
    "Zip Files": [".zip", ".rar", ".tgz", ".gz", ".xz", ".tar"],
    "Excel Files": ".xlsx",
    "CSV Files": ".csv",
    "Video Files": ".mp4",
    "Image Files": [".jpeg", ".png", ".jpg", ".svg"],
    "PowerBI Files": ".pbix",
    "SQL Files": ".sql",
    "Database Files": [".dbc", ".db"],
    "Log Files": ".log",
    "Programming Files": [".html", ".htm", ".md", ".css"],
    "Other Files": ".*"
}

files_list = []

def create_folders():
    '''
    Create folders for respective files types.
    '''
    for dir in dirs_map.keys():
        try:
            if os.path.exists(c_path + dir) != True:
                os.mkdir(c_path + dir)
        except Exception as e:
            print(f"Cannot make director {c_path + dir} - {e}")

def check_file_exists(c_path, dir, file):
    print("Checking if file exists")
    file_path = pathlib.Path(c_path) / dir / file #os.path.join(c_path, dir, file)
    file_path = file_path.as_posix()
    print(file_path)
    print("before if else")
    # if pathlib.Path.exists(file_path):
    if os.path.exists(file_path):
        print(f"{file} exists.")
        # check file modification time 
        # print("STATS...")
        # stats = os.stat(file)
        # print(f"Last Modified: {datetime.fromtimestamp(stats.st_mtime_ns)}")
        return True 
    else:
        # print("its else")
        print("returning false")
        return False

def files_sorter(dir, extn):
    '''
    Moves files to respective folders.
    '''
    for file in files_list:
        try: 
            file = str(file)
            if os.path.isfile(c_path + file):
                file_extn = "." +  file.split(".")[-1]
                if file_extn == extn or file_extn in extn:
                    # shutil.copy(c_path + file, c_path + dir)
                    # shutil.move(c_path + file, c_path + archive_folder)
                    # test
                    print(c_path + file)
                    # # Check if file already present in destination folder
                    if not check_file_exists(c_path, dir, file):
                        print(f"File doesn't exists. Copying file.. {file}")
                        shutil.copy(c_path + file, c_path + dir)
                        shutil.move(c_path + file, c_path + archive_folder)
                    else:
                        print(f"File already exists - {file}")
                        name, extension = os.path.splitext(file)
                        timestamped_file = f"{name}_{timestamp}{extension}"
                        print(f"Copying with timestamp.. {timestamped_file}")
                        shutil.copy(os.path.join(c_path, file), os.path.join(c_path, dir, timestamped_file))
                        shutil.move(os.path.join(c_path, file), os.path.join(c_path, archive_folder, timestamped_file))
                        

        except Exception as e:
            print(f"Error while copying/moving {file} - {e}")

def folders_sorter():
    '''
    Sorts folders
    '''
    pre_folders = dirs_map.keys() 
    folders = os.listdir(os.path.join(drive, folder_path))
    try: 
        for folder in folders:
            if os.path.isdir(c_path + folder):
                archive_folders = re.fullmatch(folder_pattern, folder)
                if archive_folders is None and folder not in pre_folders: 
                    shutil.move(c_path + folder, c_path + archive_folder)
    except Exception as e:
        print(f"Error while sorting folder {folder} - {e}")


def zip_archive_folders():
    pass

if __name__ == "__main__":
    # accept input from user for folder path and drive
    print("Create Folders --")
    create_folders()
    print(f"Created Folders in {c_path}")
    # print("Copy and Archive -- ")
    for dir, extn in dirs_map.items():
        files_list.extend(os.listdir(os.path.join(drive, folder_path)))
        files_sorter(dir, extn)
        files_list.clear()
    folders_sorter()
    print(end=LINE_CLEAR)
    print("******************************* Done Sorting Files and Folders *********************************************")
