# Write lambda function which using filter() return count of even numbers

CountEven = lambda No: No % 2 == 0


def main():
    Data = [1,4,7,9,10,14]
    print(Data)

    FData = list(filter(CountEven, Data))
    print("Data after filter :",len(FData))


if __name__ == "__main__":
    main()