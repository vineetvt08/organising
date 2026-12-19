"""
File Organizer Script

What this does:
- Organizes files in the current folder into subfolders
  based on file type (pdf, images, text, etc.)

How to use:
1. Place this script INSIDE the folder you want to organize
2. Double-click or run: python sorter.py
3. Files will be moved into folders automatically

Important:
- This will MOVE files (not copy)
"""
import os
import shutil
def move():
    
    try:
        folder=['text','image','pdf','others']
        '''source=input("Enter Source Folder path:\n")
        if not os.path.exists(source):
            print("Source file does not exist")
            return'''
        source_folder=os.path.dirname(os.path.abspath(__file__))
        '''destination=input("Enter Destination Folder path:\n")
        if not os.path.exists(destination):
            os.makedirs(destination)'''
        destination_folder_abs=source_folder
        Rules={".txt":"text",".pdf":"pdf",".jpg":"image",".png":"image",".docx":"documents","other":"others","Folders":"folders"}
        for i in Rules.values():
            pathtemp=os.path.join(destination_folder_abs,i)
            os.makedirs(pathtemp,exist_ok=True)    
        
        print("Starting File organization....")
        for i in os.listdir(source_folder):
            if i in Rules.values():
                continue
            source_file=os.path.join(source_folder,i)
            if os.path.isdir(source_file):
                destination_folder=os.path.join(destination_folder_abs,Rules["Folders"])
                shutil.move(source_file,destination_folder)
                print("Moved folder ",i," to ",Rules[y])
            x,y=os.path.splitext(i)
            if y in Rules.keys():
                y=y.lower()
                destination_folder=os.path.join(destination_folder_abs,Rules[y])
                shutil.move(source_file,destination_folder)
                print("Moved ",i," file to ",Rules[y]," folder")
            else:
                destination_folder=os.path.join(destination_folder_abs,Rules["other"])
                shutil.move(source_file,destination_folder)
                print("Moved ",i," file to ",Rules["other"]," folder")
        print("Successfully moved")
    except Exception as e:
        print("Error Occured")
        print(e)
    input("Press Entere to exit")
        
move()
