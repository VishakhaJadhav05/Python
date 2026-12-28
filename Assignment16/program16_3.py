# write a function which will accept two numbes from userr and return addition of that two numbers

def Add(A, B):
    return A + B

def main():
     No1 = int(input("Enter first number :"))
     No2 = int(input("Enter second number :"))

     iRet = Add(No1,No2)
     print("Addition is:", iRet)

if __name__ == "__main__":
    main()