# Write lambda function which accepts two number and return addition of it

Addition = lambda A, B : A + B

def main():
    A = int(input("Enter first number :"))
    B = int(input("Enter second number :"))
    iRet = Addition(A,B)
    print(iRet)
if __name__ == "__main__":
    main()