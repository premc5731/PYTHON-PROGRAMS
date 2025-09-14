

class Arithematic:
    def __init__(self, A, B):
        self.No1 = A
        self.No2 = B

    def Addition(self):
        result = 0
        result = self.No1 + self.No2
        return result

def main():
    print("Enter first number : ",end="")
    Value1 = int(input())

    print("Enter second number : ",end="")
    Value2 = int(input())

    obj = Arithematic(Value1,Value2)
    Ret = obj.Addition()

    print("Addition is : ",Ret)


if __name__ == "__main__":
    main()