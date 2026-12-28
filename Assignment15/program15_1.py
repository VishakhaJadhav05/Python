# Write lambda function which using map() return list of square of each number

square =lambda no: no ** 2

def main():
    Data = [1,2,3,4,5]

    print(Data)
    Mdata = list(map(square,Data))
    print("Data after map:",Mdata)
    
if __name__ == "__main__":
    main()