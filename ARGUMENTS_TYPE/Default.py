
def CalculatePercentage(Obtained , Total = 500):
    output = ((Obtained / Total) * 100) #int / int -> float 
    return output


def main():

    print("Enter obtained marks")
    value2 = int(input())

    result = CalculatePercentage(value2) # Default  argumnets

    print("percentage is :",result)

    
if __name__ == "__main__":   # starter
    main()                               #from line 17 again we will get control flow here 