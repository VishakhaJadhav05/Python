# Write lambda function which accepts one number and return cube of that number


Cube = lambda A : A ** 3

def main():
    Value = int(input("Enter a number :"))
    iRet = Cube(Value)
    print(iRet)

if __name__ == "__main__":
    main()

