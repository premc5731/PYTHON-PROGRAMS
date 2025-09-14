
def CalculatePercentage(Obtained = 400 , Total = 500):
    output = ((Obtained / Total) * 100) #int / int -> float 
    return output


def main():
    
    result = CalculatePercentage(350, 400) # Default  argumnets
    result = CalculatePercentage(350) # Default  argumnets
    result = CalculatePercentage() # Default  argumnets

    print("percentage is :",result)

    
if __name__ == "__main__":   # starter
    main()                               #from line 17 again we will get control flow here 