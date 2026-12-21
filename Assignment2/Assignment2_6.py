# Assignment 2 
# Question 6: Write a program that accepts two numbers from user and prints their addition, subtraction, multiplication and division.


A = int(input("Enter 1st number :"))
B = int(input("Enter 2nd number :"))

print("Addition is :", A + B)
print("Substraction is :", A - B)
print("Multiplication is :", A * B)

if B != 0:
    print("Division:", A / B)
else:
    print("Division is not possible (division by zero)")