# Write lambda function which accepts three numbers and return largest number of it

Largest = lambda A,B,C : A if ((A > B) & (A > C)) else(B if ((B > A) & (B > C)) else C)
def main():
    A = int(input("Enter first number :"))
    B = int(input("Enter second number :"))
    C = int(input("Enter third number :"))
    iRet = Largest(A,B,C)
    print(iRet)
if __name__ == "__main__":
    main()