#write a function which will accept one number and display whether it is Even number or Odd number

def ChkNum(No):
    if No % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

def main():
    ChkNum(10)

if __name__ == "__main__":
    main()