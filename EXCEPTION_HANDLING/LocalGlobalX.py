
no = 11 # global

def fun():
    global no
    print("Inside Fun")
    x = 21 # local accesible form 6 to 9
    print("Value of x is : ",x) # 21
    no = no + 1
    print("Value of no : ",no) # 12


def main():
    print("Value of no before fun :",no) # 11
    fun()
    print("Value of no after fun :",no)  # 12 

if __name__ == "__main__":
    main()

# global no u have to explicitly say that no is global other wise 
# it will create a new no variable of local

# there is no register , static storage class in python
# and extern is like global