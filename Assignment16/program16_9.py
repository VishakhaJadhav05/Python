# write a program which display first 10 even numbers on screen 

def Display():
    iCnt = 1
    while(iCnt <= 10):
        print(iCnt * 2)
        iCnt = iCnt + 1

    
def main():
    Display()
    
if __name__ == "__main__":
    main()