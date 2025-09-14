import os

def main():
    print("PID if parent process is : ",os.getppid())  # cmd is our parent once u run
    # this prgm u will see what happening run multiple times  then onlu will get the 
    # difference 
    print("PID if current process is : ",os.getpid())

if __name__  == "__main__":
    main()