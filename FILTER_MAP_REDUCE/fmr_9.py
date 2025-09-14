from Marvellous_FMR import filterX,mapX,reduceX

CheckEven = lambda No: No % 2 == 0  
Increase = lambda No: No + 1  
Sum = lambda A,B: A+B  



def main():
    Data = []
    print("Enter number of elemnts")
    size = int(input())

    print("Enter numeric values")
    for i in range(size):
        no = int(input())
        Data.append(no)   
    print("input data :",Data)

    FData = list(filterX(CheckEven,Data))
    print("filter output :",FData)

    MData = list(mapX(Increase,FData))
    print("map output ",MData)

    RData = reduceX(Sum,MData)
    print("reduce output : ",RData)

if __name__ == "__main__":
    main()
