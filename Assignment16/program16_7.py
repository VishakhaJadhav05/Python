# write a function which accept Number from user and returns True if number is divisible by 5 otherwise return False
def ChkNum(No):
    if(No % 5 == 0):
        return True
    else:
        return False
    
def main():
    Value = int(input("Enter a number: "))

    bRet = ChkNum(Value)

    if(bRet == True):
        print("True")
    else:
        print("False")
    

if __name__ == "__main__":
    main()