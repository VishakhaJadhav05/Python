# Accept N number from user and store it into list. print Minimum element from  that list

from functools import reduce

def Minimum(A , B):
    if A < B:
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
    RData = reduce(Minimum, Data)
    print("Minimum number :",RData)
    

if __name__ == "__main__":
    main()