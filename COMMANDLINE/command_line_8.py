import sys
import Addition_module as add

def main():
   if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h"):
            print("This application is use to perform addition of two numbers")
            return
        if(sys.argv[1] == "--u"):
            print("Execute the code as : ")
            print("python Filename.py First_Input Second_Input")
            return

   if(len(sys.argv) != 3):
       print("insufficient number of arguments")
       print("Ypu can use --h for help and --u for usage")
       return
   
   value1 = int(sys.argv[1])
   value2 = int(sys.argv[2])
   Result =  add.Addition(value1,value2)
   print("Addition is : ",Result)


if __name__ == "__main__":
    main()