# Tuple

# syntax : ()
# Heterogeneous 
# ordered
# indexed
# data immutubale
# tuple is immutubale
# duplicate allowed

data = (10,"Hello",90.67,True,10)
print("Datatype is : ",type(data))
print("Length is : ",len(data))
print(data)

print(data[0])
print(data[1])

# data[0] = 11  immutable
# data.append(10) there is no such method ".append"

print("data using loop")
for value in data:
    print(value)

print("printing index")
for index in range(len(data)):
    print(index)

