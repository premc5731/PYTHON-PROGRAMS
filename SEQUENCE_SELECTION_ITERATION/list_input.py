

def main():
    print("Enter number of elements")
    size = int(input())

    Data = list() # calling list constructor

    print("Enter the values")
    for i in range(size):
        no = int(input())
        Data.append(no)

    print("Entered elements are : ")
    for value in Data:
        print(value)

    print("sum is :",sum(Data))


if __name__ == "__main__":
    main()