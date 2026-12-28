# Write lambda function which using map() return list of Even of  number

Even =lambda no: no % 2 == 0

def main():
    Data = [11,22,33,44,66,77]

    print(Data)
    Fdata = list(filter(Even,Data))
    print("Data after filter :",Fdata)
    
if __name__ == "__main__":
    main()