# Accept N number from user and store it into list. print Maximum element from  that list

from functools import reduce

def Maximum(A , B):
    if A > B:
        return A
    else:
        return B
    
def main():
    Value = int(input("Number of elemnts : "))
    Data = []
    print("Enter Elements: ")
    for i in range(Value):
        No = int(input())
        Data.append(No)

    print(Data)
    RData = reduce(Maximum, Data)
    print("Maximum number :",RData)
    

if __name__ == "__main__":
    main()