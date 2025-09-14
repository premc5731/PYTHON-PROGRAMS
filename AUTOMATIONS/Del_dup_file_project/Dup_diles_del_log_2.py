import os
import sys
import time
import hashlib # used to calculate checksum
import schedule


def LogHeader(dir_path):

    timestamp = time.ctime()

    filename = "MarvellousLog %s.log" %(timestamp)
    filename = filename.replace(" ","_")
    filename = filename.replace(":","_")
    filename = filename.replace("__","_")

    filename = os.path.join(dir_path,filename)
    fobj = open(filename,"w")

    Border = "-"*44
    fobj.write(Border+"\n")
    fobj.write("This is a log file of marvellous automation script\n")
    fobj.write(Border+"\n")

    return fobj

def LogFooter(fobj):
    Border = "-"*44
    timestamp = time.ctime()


    fobj.write(Border+"\n")
    fobj.write("This file is created at\n"+timestamp+"\n")
    fobj.write(Border+"\n")



def CalculateCheckSum(path,BlockSize = 1024):
    fobj = open(path,'rb')

    hobj = hashlib.md5()

    buffer = fobj.read(BlockSize)
    while(len(buffer) > 0):
        hobj.update(buffer)
        buffer = fobj.read(BlockSize)

    fobj.close()

    return hobj.hexdigest()

def DirectoryWatcher(DirectoryName = "Marvellous"):
    
    flag = os.path.isabs(DirectoryName)

    if(flag == False):
        DirectoryName = os.path.abspath(DirectoryName)

    flag = os.path.exists(DirectoryName)

    if(flag == False):
        print("The path is invalid")
        exit()

    flag = os.path.isdir(DirectoryName)

    if flag == False:
        print("Path is valid but target is not a directory")
        exit()

    for FolderName, SubFolderNames, FileNames in os.walk(DirectoryName) :
        
        for fname in FileNames:
            fname = os.path.join(FolderName,fname)
            checksum = CalculateCheckSum(fname)
            print("File name : ",fname)
            print("Checksum : ",checksum)
            print()
            
    timestamp = time.ctime()

    filename = "MarvellousLog %s.log" %(timestamp)
    filename = filename.replace(" ","_")
    filename = filename.replace(":","_")
    filename = filename.replace("__","_")

    fobj = open(filename,"w")

    Border = "-"*44
    fobj.write(Border+"\n")
    fobj.write("This is a log file of marvellous automation script\n")
    fobj.write("This is a Directory cleaner script\n")
    
    fobj.write(Border+"\n")

    fobj.write(Border+"\n")
    fobj.write("This file is created at\n"+timestamp+"\n")
    fobj.write(Border+"\n")


def FindDuplicate(DirectoryName = "Marvellous"):
    
    flag = os.path.isabs(DirectoryName)

    if(flag == False):
        DirectoryName = os.path.abspath(DirectoryName)

    flag = os.path.exists(DirectoryName)

    if(flag == False):
        print("The path is invalid")
        exit()

    flag = os.path.isdir(DirectoryName)

    if (flag == False):
        print("Path is valid but target is not a directory")
        exit()

    Duplicate = {}

    for FolderName, SubFolderNames, FileNames in os.walk(DirectoryName) :
        
        for fname in FileNames:
            fname = os.path.join(FolderName,fname)
            checksum = CalculateCheckSum(fname)

            if(checksum in Duplicate):
                Duplicate[checksum].append(fname)

            else:
                Duplicate[checksum] = [fname]

    return Duplicate
            
def DisplayResult(MyDict):
    Result = list(filter(lambda x : len(x) > 1, MyDict.values()))

    Count = 0

    for value in Result:
        for subvalue in value:
            Count = Count + 1
            if(Count > 1):
                os.remove(subvalue)
        Count = 0

def DeleteDuplicate(path):

    MyDict = FindDuplicate(path)
    Result = list(filter(lambda x : len(x) > 1, MyDict.values()))


    folder_path = os.path.join(path,"LogFiles")

    flag = os.path.exists(folder_path)
    if flag == False:
        os.mkdir(folder_path)

    Count = 0
    Cnt = 0

    fobj = LogHeader(folder_path)

    for value in Result:
        for subvalue in value:
            Count = Count + 1
            
            if(Count > 1):
                # print("Deleted file : ",subvalue)
                fobj.write(subvalue)
                temp_str = " deleted at : %s \n" %(time.ctime())
                fobj.write(temp_str)
                os.remove(subvalue)
                Cnt = Cnt + 1
        Count = 0

    print("Total deleted files : ",Cnt)
    temp_str = "Total deleted files : %s \n" %(Cnt)
    fobj.write(temp_str)

    LogFooter(fobj)

    
def main():

    Border = "-"*44
    print(Border)
    print("------------Marvellous Automation-----------")
    print(Border)   
     
    if(len(sys.argv) == 2) :
        if((sys.argv[1] == "--h")  or (sys.argv[1] == '--H')):
            print("This application is used to perform directory cleaning")
            print("This is the directory automation script")
        elif((sys.argv[1] == "--u")  or (sys.argv[1] == '--U')):
            print("Use the given script as ")
            print("ScriptName.py  NameOfDirectory timeinterval")
            print("Please provide valid absolute path")
        else:
            print("Invalid number of command line arguments")
            print("Use the given flags as : ")
            print("--h is used to display the help")
            print("--u is used to display the usage")

    if(len(sys.argv) == 3):
            schedule.every(int(sys.argv[2])).minutes.do(lambda : DeleteDuplicate(sys.argv[1]))

            while True:
                schedule.run_pending()
                time.sleep(1)
    else:
        print("Invalid number of command line arguments")
        print("Use the given flags as : ")
        print("--h is used to display the help")
        print("--u is used to display the usage")

    print(Border)
    print("-------Thank you for using our script-------")
    print("------------Marvellous Infosystems----------")
    print(Border)
            
if __name__ == "__main__":
    main() 