import sys 

def main():
    print("Number of command line arguments are : ",len(sys.argv))
    
    print("List of command line arguments are")

    for icnt in range(len(sys.argv)):
        print(icnt," command line argument is :",sys.argv[icnt])

    print("---------------------------------------------")

    for value in sys.argv:
        print(value)




if __name__ == "__main__":
    main()