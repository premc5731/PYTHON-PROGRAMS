# Set

# syntax : {}
# Heterogeneous 
# unordered
# unindexed
# data immutubale
# set is mutubale
# duplicate not allowed

data = {10,90.67,"hello",True,10}
print("datatype is : ",type(data))
print("length is : ",len(data))

print(data)
# print(data[0])
data.add(71) # whole set is created at new location
print(data)
data.remove(10)
print(data) # whole set is created at same location

print("Data using loop")
for value in data:
    print(value) # sequence  get changed