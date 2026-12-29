# Accept 1 number from user and display specific pattern

def Pattern(No):
    for i in range(No):
        for j in range(No):
            print("*",end= " ")
        print()
            
def main():
    Value = int(input("Enter a number : "))
    Pattern(Value)

if __name__ == "__main__":
    main()