# Write lambda function which using reduce() return maximum elements

from functools import reduce

Maximum =lambda A, B : A if A > B else B

def main():
    Data = [10,80,30,40,50]
    print(Data)

    RData = reduce(Maximum,Data) 
    print("Maximum elements :",RData)


if __name__ == "__main__":
    main()