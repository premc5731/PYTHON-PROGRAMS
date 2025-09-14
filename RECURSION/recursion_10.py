# input : 4
# output : 10  (4+3+2+1)

def Display(No):
    Sum = 0
    while(No >= 1):
        Sum = Sum + No
        No = No - 1

    return Sum

def main():
    ret = Display(4)
    print("Summation is : ",ret)
    

if __name__ == "__main__":
    main()