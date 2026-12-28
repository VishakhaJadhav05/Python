# Write lambda function which using reduce() return product of all elements

from functools import reduce

Product = lambda A,B : A * B


def main():
    Data = [1,4,7,9,10]
    print(Data)

    RData = reduce(Product, Data)
    print("Data after reduce :",RData)


if __name__ == "__main__":
    main()