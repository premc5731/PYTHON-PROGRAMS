
# List

# syntax : []
# Heterogeneous 
# ordered
# indexed
# data mutubale
# list mutubale
# duplicate allowed



data = [10,"Hello",30.21]

print("Datatype is : ",type(data))
print("Length is : ",len(data))
print(data[0])
print(data[1])
print(data[2])

data[0] = 11
print(data[0])

data.append(40)
print(data[3])

data.append(40)
print(data[4])

data.append(True)
print(data[5])

print("Date display using loop")
for value in data:
    print(value)


print(data)


