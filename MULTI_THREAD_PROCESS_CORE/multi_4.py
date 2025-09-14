import threading

def Display():
    print("Inside Display")

def main():
    print("Inside main")
    T1 = threading.Thread(target = Display) # thread created
    T1.start()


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