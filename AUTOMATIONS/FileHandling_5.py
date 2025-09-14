import os
import sys

def main():

    print("Enter the name of file that you want to read : ",end = "")
    file_name = input()

    ret = os.path.exists(file_name)

    if(ret == True):
        print("File is present in the current directory")
        fobj = open(file_name,"r")
        buffer = fobj.read()
        print("-------------------")
        print("Datatype of buffer is : ",type(buffer))
        print("size of buffer is : ",sys.getsizeof(buffer))
        print("-------------------")
        print("Data from file is : ",buffer)

        fobj.close()

    else:
        print("There is no such file")


    

if __name__ == "__main__":
    main()