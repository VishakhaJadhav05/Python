# Write lambda function which accepts Two numbers and return minimum number


Min =lambda A,B : A if A < B else B

def main():
    Value1 = int(input("Enter a number :"))
    Value2 = int(input("Enter a number :"))
    iRet = Min(Value1,Value2)
    print(iRet)

if __name__ == "__main__":
    main()

