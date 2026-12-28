# Write lambda function which using filter() return list of numbers divisible by 3 and 5

Divisibility = lambda No: (No % 5 == 0) & (No % 3 ==0)

def main():
    Data = [12,10,30,15,20,25]
    print(Data)

    FData = list(filter(Divisibility, Data))
    print("Data after filter :",FData)


if __name__ == "__main__":
    main()