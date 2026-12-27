# Write lambda function which accepts one number and return True if number is even otherwise False

Even = lambda A : True if (A % 2) == 0 else False

def main():
    A = int(input("Enter a number :"))
    iRet = Even(A)
    print(iRet)
if __name__ == "__main__":
    main()