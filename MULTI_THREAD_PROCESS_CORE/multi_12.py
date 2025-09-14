import os

def fun(No):
    sum = 0
    for i in range(1,No):
        sum = sum + (i*i*i)

    return sum

def main():
    ret = fun(1000)
    print(ret)

if __name__ == "__main__":
    main()