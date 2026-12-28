# Write lambda function which using map() return list of odd of  number

Odd =lambda no: no % 2 == 1

def main():
    Data = [11,22,33,44,66,77]

    print(Data)
    Fdata = list(filter(Odd,Data))
    print("Data after filter :",Fdata)
    
if __name__ == "__main__":
    main()