
def main():
    Ans = 0
    
    try:
        print("Enter first number : ",end = "")
        no1 = int(input())

        print("Enter second number : ",end = "")
        no2 = int(input())

        Ans = no1 / no2

    except ZeroDivisionError as zobj:  # specific class
        print("Exception ocurred due to second input : ",zobj)

    except ValueError as vobj:  # specific class
        print("Invalid datatype of input : ",vobj)

    except Exception as eobj:  # Generic class
        print("Exception occured : ",eobj)

    finally:
        print("Inside finally block")

    print("Division is : ",Ans,end="")

if __name__ == "__main__":
    main()

# why u should not write exception except at start because if u
#  write it first then it will catch all exceptions so we dont
#  know which exception will come so we cant write any specif work 
# to do that type of exception so we write specific except block 
# to do any specfifc for for that kind of exception while u cant 
# do in generic exception because u dont know which exception will 
# come



# def = procedural
# lambda = functional
# class = object oriented
# scripting

# catch is used in another library then they thought exception but 
# they have to give class name exception so they decided to give 
# except

