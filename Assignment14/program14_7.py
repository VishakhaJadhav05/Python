# Write lambda function which accepts one number and return True if number is divisible by 5 otherwise False

ChkDivisibility = lambda A : True if (A % 5) == 0 else False

def main():
    A = int(input("Enter a number :"))
    iRet = ChkDivisibility(A)
    print(iRet)
if __name__ == "__main__":
    main()