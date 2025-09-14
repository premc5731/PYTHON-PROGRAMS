def Addition(No1,No2):
    ans = 0
    ans = No1 + No2
    return ans

def main():
    value1 = int(input("Enter first no : "))
    value2 = int(input("Enter second no : "))

    Result = Addition(value1,value2)
    print("Addition is :",Result)

if __name__ == "__main__":
    main()