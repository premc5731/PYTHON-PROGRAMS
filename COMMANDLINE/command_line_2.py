import sys 

def main():
    print("Number of command line arguments are : ",len(sys.argv))
    print("Datatype of argv is :",type(sys.argv))
    print("First command line argument : ",sys.argv[0])
    print("second command line argument : ",sys.argv[1])
    print("third command line argument : ",sys.argv[2])
    print("fourth command line argument : ",sys.argv[3])



if __name__ == "__main__":
    main()