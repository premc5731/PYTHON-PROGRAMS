# input : 4
# output : 10  (4+3+2+1)

def Display(No):
    Sum = 0
    for i in range(1,No+1):
        Sum = Sum + i

    return Sum

def main():
    ret = Display(4)
    print("Summation is : ",ret)
    

if __name__ == "__main__":
    main()