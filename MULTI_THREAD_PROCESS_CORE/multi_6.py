import threading


def Display(Value1,Value2):
    print("Inside Display",Value1,Value2)
    for i in range(1000):
        print(i)

def main():
    print("Inside main")
    T1 = threading.Thread(target = Display,args = (11,21)) # thread created
    T1.start()
    print("End of main")


if __name__  == "__main__":
    main()

# thread life cycle:
# new create => T1 = threading.Thread

# Runnable => T1.start()
# PVM will schedule thread from runnable to Running
# Running

# waiting

# Dead

# target = Display here Display is a callback function

# Dentist example for thread life cycle

#callback func = func defined by programmer but called by another entity (PVM)
#  T1 = threading.Thread(target = Display)  thread create kar display call kar 

# args = (11,) giving 11 to pvm -> pvm will give to Display

# x = 11
# print(type(x)) # int

# y = "Hello"
# print(type(y)) # str

# z = ("Hello")
# print(type(z)) # str

#***********************************************
# a = ("Hello",)
# print(type(a))  # tuple

# a = ("Hello","World")
# print(type(a))  # tuple

# try not to return the value in callback function
#***********************************************