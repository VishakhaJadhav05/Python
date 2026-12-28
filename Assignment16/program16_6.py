# write a function which accept Number from user and check whether number is positive, negative or zero

def ChkNum(No):
    if(No == 0):
        print("Zero")
    elif(No < 0):
        print("Negative Number")
    else:
        print("Positive Number")
    

def main():
     Value = int(input("Enter a number:"))

     ChkNum(Value)

if __name__ == "__main__":
    main()