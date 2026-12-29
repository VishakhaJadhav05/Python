# Accept a number from user and print Addition of digits in that number

def SumDigit(No):
    iSum = 0
    Last_Digit = 0

    while No != 0:   
        Last_Digit = No % 10
        iSum = iSum + Last_Digit
        No = No // 10
    return iSum
          
def main():
    Value = int(input("Enter a number : "))
    Result = SumDigit(Value)
    print("Addition of digits are : ",Result)
    

if __name__ == "__main__":
    main()