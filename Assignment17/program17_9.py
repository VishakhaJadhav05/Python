# Accept a number from user and print number of digits in that number

def Frequency(No):
    iCnt = 0

    while No != 0:    
        iCnt = iCnt + 1
        No = No // 10
    return iCnt
          
def main():
    Value = int(input("Enter a number : "))
    Result = Frequency(Value)
    print("Number of digits are : ",Result)
    

if __name__ == "__main__":
    main()