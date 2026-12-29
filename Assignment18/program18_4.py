# Accept N number from user and store it into list.also accept one number to search and print frequency of that number in list


def Search(Arr,no):
    iCnt = 0
    for i in range(len(Arr)):
        if no == Arr[i]:
            iCnt = iCnt + 1

    return iCnt
    
def main():
    Value = int(input("Number of elemnts : "))
    Data = []
    print("Enter Elements: ")
    for i in range(Value):
        No = int(input())
        Data.append(No)

    print(Data)
    no = int(input("Element to serach : "))
   
    iRet = Search(Data,no) 
    print(iRet)
    

if __name__ == "__main__":
    main()