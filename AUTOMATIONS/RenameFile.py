
import os

def RenameFile(dirname):

    Directory_name = dirname

    flag = os.path.isabs(dirname)

    if(flag == False):
        Directory_name = os.path.abspath(Directory_name)

    flag = os.path.exists(Directory_name)

    if(flag == False):
        print("path is invalid")
        exit()

    flag = os.path.isdir(Directory_name)

    if(flag == False):
        print("path is valid but target is not directory")
        exit()
    
    for FolderName, SubFolderNames, FileNames in os.walk(dirname):

        for fname in FileNames:
            prefix,extension = os.path.splitext(fname)
            prefix_name =prefix[0:7] 
            suffix_name =prefix[7:] 
            print("pre, suf",prefix_name,"   ",suffix_name)
            newfile_name = "program%s%s" %(suffix_name,extension)
            src_path = os.path.join(FolderName,fname)
            dst_path = os.path.join(FolderName,newfile_name)

            os.rename(src_path,dst_path)    

        print("Renaming files Completed")
        break

def main():

    print("Enter the directory name : ",end = "")
    dir_name = input()
    # print("Enter the prefix file name : ",end="")
    # prefix_fname = input()
    # print("Enter the suffix counter starting number : ",end="")
    # suffix_count = int(input())
    # print("Enter the extension with dot : ",end="")
    # ext_fname = input()

    RenameFile(dir_name)

if __name__ == "__main__":
    main()
    