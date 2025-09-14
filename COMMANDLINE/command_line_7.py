import sys
import Addition_module as add

def main():
   if(len(sys.argv) != 3):
       print("insufficient number of arguments")
       return
   
   value1 = int(sys.argv[1])
   value2 = int(sys.argv[2])
   Result =  add.Addition(value1,value2)
   print("Addition is : ",Result)


if __name__ == "__main__":
    main()