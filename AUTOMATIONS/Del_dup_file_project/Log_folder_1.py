import os

print("Enter a path : ")
path = input()

folder_path = os.path.join(path,"LogFiles")

os.mkdir(folder_path)