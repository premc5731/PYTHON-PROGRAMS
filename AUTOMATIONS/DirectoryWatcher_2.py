import os

def main():

    print("Enter the name of Directory: ",end = "")
    DirName = input()

    ret = os.path.isabs(DirName)

    if(ret == True):
        print("Input is absolute path")
    else:
        print("Input is relative path") 
        new_path = os.path.abspath(DirName)  # converting relative path into absolute path 
        print("Updated path : ",new_path)

if __name__ == "__main__":
    main()


# Absolute path
# C:\Users\premc\Desktop\PY_ML_GENAI_MI\AUTOMATIONS\Marvellous\AI

# relative path
# Marvellous\AI\X.txt