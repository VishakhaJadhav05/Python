# Write lambda function which accepts two number and return multiplication of it

Multiplication = lambda A, B : A * B

def main():
    A = int(input("Enter first number :"))
    B = int(input("Enter second number :"))
    iRet = Multiplication(A,B)
    print(iRet)
if __name__ == "__main__":
    main()