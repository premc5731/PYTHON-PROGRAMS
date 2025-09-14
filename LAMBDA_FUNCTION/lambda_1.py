
def Addition(A,B):
    return A+B

def main():
    Add = lambda A,B: A+B
    Ret = Add(10,11)
    print("Addition is : ",Ret)

    Ret = Addition(10,20)
    print("Addition is : ",Ret)



if __name__ == "__main__":
    main()