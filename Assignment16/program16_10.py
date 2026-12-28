# write program which accept name from user and display length of its name

def CountLen(str):
    Cnt = len(str)
    print(Cnt)

def main():
    Name = input("Enter a Name: ")

    CountLen(Name)
    
if __name__ == "__main__":
    main()