# Write a program which accepts 2 numbers and prints addition, subtraction, multiplication and division

Add = lambda a,b : a + b
Subtract = lambda a,b : a - b
Multiply = lambda a,b : a * b
Divide = lambda a,b : a / b

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    result = Add(No1,No2)
    print("Addition is : ", result)

    result = Subtract(No1,No2)
    print("Subtraction is : ", result)

    result = Multiply(No1,No2)
    print("Multiplication is : ", result)

    result = Divide(No1,No2)
    print("Division is : ", result)

if __name__ == "__main__":
    main()