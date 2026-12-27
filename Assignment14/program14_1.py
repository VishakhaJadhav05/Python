# Write lambda function which accepts one number and return square of that number

Square = lambda A : A ** 2

def main():
    Value = int(input("Enter a number :"))
    iRet = Square(Value)
    print(iRet)

if __name__ == "__main__":
    main()
