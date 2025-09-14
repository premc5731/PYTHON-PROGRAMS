import sys 

def main():
    print("Number of command line arguments are : ",len(sys.argv))
    
    print("List of command line arguments are")

    for icnt in range(1,len(sys.argv)):
        print(icnt," command line argument is :",sys.argv[icnt])

    print("---------------------------------------------")

    icnt = 1
    while(icnt < len(sys.argv)):
        print(sys.argv[icnt])
        icnt += 1




if __name__ == "__main__":
    main()