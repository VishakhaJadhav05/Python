# write program which call functions from Arithmetic module by accepting parameters from user

import Arithmetic

def main():
    Value1 = int(input("Enter first value:"))
    Value2 = int(input("Enter second value:"))   

    Ans = Arithmetic.Add(Value1,Value2)
    print("Addition is :", Ans)

    Ans = Arithmetic.Sub(Value1,Value2)
    print("Substraction is :", Ans)

    Ans = Arithmetic.Mult(Value1,Value2)
    print("Multiplication is :", Ans)

    Ans = Arithmetic.Div(Value1,Value2)
    print("Division is :", Ans)


if __name__ == "__main__":
    main()