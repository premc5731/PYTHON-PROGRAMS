# Dictionary

# syntax : {Key : Value}
# Heterogeneous 
# ordered
# indexed (not numeric)
# key duplicate allowed but old gets overwritten
# value duplicate allowed
# data mutable(Value)

# 

data = {"Name":"Let us C",
        "Author":"Y Kanedkar",
        "price":340,
        "publication":"BPB publication",
        #"Name":"Let us c++"
        }

print("Datatype is :",type(data))
print("Length is :",len(data))
print(data)

print("-------------------------------")
print(data["Author"])
data["price"] = 400
print(data)

print("-------------------------------")
print("Loop to display keys")

for x in data:
    print(x)

print("-------------------------------")
print("loop to display values")
for x in data.values():
    print(x)

print("-------------------------------")
print("loop to display key and value")
for X,Y in data.items():
    print(X,Y)
    

