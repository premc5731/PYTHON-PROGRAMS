

def main():

    print("Enter the name of file that you want to create : ",end = "")
    file_name = input()

    fobj = open(file_name,"x")  # exclusive mode

if __name__ == "__main__":
    main()