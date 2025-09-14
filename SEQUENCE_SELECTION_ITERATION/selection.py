def main():
    print("Enter your age")
    age = int(input())
    if(age < 18):
        print("You are not eligible for voiting")
    else:
        print("You are eligible for voiting")    

if __name__ == "__main__":
    main()