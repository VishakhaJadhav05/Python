# Accept N number from user and store it into list.print Addition of all elements from that list

from functools import reduce

def Sum(A , B):
    return A + B
    
def main():
    Value = int(input("Number of elemnts : "))
    Data = []
    print("Enter Elements: ")
    for i in range(Value):
        No = int(input())
        Data.append(No)

    print(Data)
    RData = reduce(Sum, Data)
    print("Addition of elements :",RData)
    

if __name__ == "__main__":
    main()