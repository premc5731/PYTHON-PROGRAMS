
def CalculatePercentage(Total, Obtained):
    output = ((Obtained / Total) * 100) #int / int -> float 
    return output


def main():

    print("Enter total marks")
    value1 = int(input())

    print("Enter obtained marks")
    value2 = int(input())

    result = CalculatePercentage(value1, value2) #positional arguments

    print("percentage is :",result)

    
if __name__ == "__main__":   # starter
    main()                               #from line 17 again we will get control flow here 