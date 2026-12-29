# Accept 1 number from user and display its factorial 

def Factorial(No):
    fact = 1
    for i in range(1,No+1, 1):
        fact = fact * i

    return fact
            
def main():
    Value = int(input("Enter a number : "))
    Result = Factorial(Value)
    print("Factorial is:",Result)

if __name__ == "__main__":
    main()