

def main():

    print("Enter the name of file that you want to create : ",end = "")
    file_name = input()

    fobj = open(file_name,"w")  

    print("Entered the data that you want to write in the file")
    data = input()

    fobj.write(data)

    fobj.close()
    

if __name__ == "__main__":
    main()