import os
import shutil

#FOLDER PATH YOU WANT TO ORGANIZE
folder_path = os.getcwd() #current working directory

#FILE TYPE MAPPING
file_types = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Videos': ['.mp4', '.avi', '.mkv'],
    'Archives': ['.zip', '.rar', '.tar.gz', '.lock', '.dll' ,'.winmd'],
    'Applications': ['.exe', '.msi', '.app', '.apk'],
    'Others': []  # For files that don't fit into the above categories
}
#create folders if they don't exist
base_path = os.getcwd()
for folder in file_types.keys(): 
    target_folder_path = os.path.join(base_path, folder)
    if not os.path.exists(target_folder_path):
        os.makedirs(target_folder_path)

#organize files
for file in os.listdir(os.getcwd()):
    file_path = os.path.join(os.getcwd(), file)

    #skip folders
    if os.path.isdir(file_path):
        continue

    #skip the python script itself so it doesn't get moved
    if file == 'main.py':
        continue

     #get file extension
     # print(os.path.splitext(file))
    file_ext = os.path.splitext(file)[1].lower()

    #create a variable to track if the file has been moved
    moved = False
    
    for folder, extensions in file_types.items():
        #checkif thge file extension matches (ignoring the empty 'others' list)
        if file_ext in extensions and folder != 'Others':
            shutil.move(file_path, os.path.join(base_path, folder))
            moved = True
            break

    if not moved:
     shutil.move(file_path, os.path.join(base_path, 'Others'))

print("files organized successfully✅") 

