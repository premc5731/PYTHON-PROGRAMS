
def main():
    Ans = 0
    
    try:
        print("Enter first number : ",end = "")
        no1 = int(input())

        print("Enter second number : ",end = "")
        no2 = int(input())

        Ans = no1 / no2

    except ZeroDivisionError as zobj:
        print("Exception ocurred due to second input : ",zobj)

    except ValueError as vobj:
        print("Invalid datatype of input : ",vobj)

    print("Division is : ",Ans,end="")

if __name__ == "__main__":
    main()