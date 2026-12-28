# write a function which accept Number from user and print that number of "*" on screen 

def Display(No):
    for i in range(1,No+1):
        print("*", end=" ")
    
def main():
    Value = int(input("Enter a number: "))

    Display(Value)
    
if __name__ == "__main__":
    main()