from functools import reduce

def CheckEven(No):       # CheckEven is callbackfunction
    return (No % 2 == 0)

def Increase(No):   # Increase is callbackfunction
    return No + 1

def Sum(A,B):     # Sum is callbackfunction
    return A+B

Data = [7,10,15,12,4,6,9,8,12,16]
print("input data :",Data)

FData = list(filter(CheckEven,Data))
print("filter output :",FData)

MData = list(map(Increase,FData))
print("map output ",MData)

RData = reduce(Sum,MData)
print("reduce output : ",RData)

