import os

def main():

    print("Enter the name of file that you want to delete : ",end = "")
    file_name = input()

    ret = os.path.exists(file_name)

    if(ret == True):
        print("File is present in the current directory")
        os.remove(file_name)

    else:
        print("There is no such file")


    

if __name__ == "__main__":
    main()