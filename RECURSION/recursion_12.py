# input : 4
# output : 24  (4*3*2*1)

def Factorial(No):
    Fact = 1
    while(No >= 1):
        Fact = Fact * No
        No = No - 1

    return Fact

def main():
    ret = Factorial(4)
    print("Summation is : ",ret)
    

if __name__ == "__main__":
    main()