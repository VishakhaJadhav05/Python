# Write lambda function which accepts one number and return True if number is odd otherwise False

Odd = lambda A : True if (A % 2) == 1 else False

def main():
    A = int(input("Enter a number :"))
    iRet = Odd(A)
    print(iRet)
if __name__ == "__main__":
    main()