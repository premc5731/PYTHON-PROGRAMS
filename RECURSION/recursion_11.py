# input : 4
# output : 10  (4+3+2+1)

Sum = 0
def Add(No):
    global Sum
    if(No >= 1):
        Sum = Sum + No
        No = No - 1
        Add(No)

    return Sum

def main():
    ret = Add(4)
    print("Summation is : ",ret)
    

if __name__ == "__main__":
    main()