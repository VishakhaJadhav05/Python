# Accept 1 number from user and return is it prime or not

def Prime(No):

    Flag = 0

    if No <= 1:
        Flag = 1

    for i in range(2, No//2 + 1):

        if No % i == 0:
            Flag = 1
            break

    if Flag == 0:
        print("It is a prime number")
    else:
        print("It is not a prime number")


            
def main():
    Value = int(input("Enter a number : "))
    Prime(Value)
    

if __name__ == "__main__":
    main()