# Write lambda function which using reduce() return addition of all elements

from functools import reduce

Addition =lambda A, B : A + B

def main():
    Data = [10,20,30,40,50]
    print(Data)

    RData = reduce(Addition,Data) 
    print("Addition of element :",RData)


if __name__ == "__main__":
    main()