from functools import reduce

CheckEven = lambda No: No % 2 == 0  # CheckEven is callback function

Increase = lambda No: No + 1  # Increase is callback function

Sum = lambda A,B: A+B  # Sum is callback function

Data = [7,10,15,12,4,6,9,8,12,16]
print("input data :",Data)

FData = list(filter(CheckEven,Data))
print("filter output :",FData)

MData = list(map(Increase,FData))
print("map output ",MData)

RData = reduce(Sum,MData)
print("reduce output : ",RData)

