
def Addition(A,B):
    result = 0
    result  = A + B
    return result


def main():
    print("Enter first number : ",end="")
    no1 = int(input())

    print("Enter second number : ",end="")
    no2 = int(input())

    Ret = Addition(no1,no2)

    print("Addition is : ",Ret)


if __name__ == "__main__":
    main()