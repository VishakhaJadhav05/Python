# Accept N number from user and store it into list. return addition of all prime numbers from that list

import MarvellousNum
from functools import reduce

def Sum(A, B):
    return A + B

def ListPrime(data):
    FData = list(filter(MarvellousNum.ChkPrime , data))
    print(FData)
    
    RData = reduce(Sum, FData)
    return RData

def main():
    Value = int(input("Number of elemnts : "))
    Data = []
    print("Enter Elements: ")
    for i in range(Value):
        No = int(input())
        Data.append(No)

    print(Data)

    Ret = ListPrime(Data)
    print(Ret)
   
    
if __name__ == "__main__":
    main()