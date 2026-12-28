# Write lambda function which using filter() return list of strings having length greater than five

Strlen = lambda str :(len(str) > 5)

def main():
    Data = ["Hello","Demo","Marvellous","Classroom","Project"]
    print(Data)

    FData = list(filter(Strlen, Data))
    print("Data after filter :",FData)


if __name__ == "__main__":
    main()