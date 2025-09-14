# input : 4
# output : * * * *

def Display(No):
    if(No >= 1):
        print("*",end = " ")
        No = No - 1
        Display(No)
    


def main():
    Display(4)
    

if __name__ == "__main__":
    main()