# Write a program which accepts one number and prints square of that number

def PrintSquare():
    No = float(input("Enter a number : "))

    sqr = No*No

    print(f"Square of {No} is {sqr}")

def main():
    PrintSquare()

if __name__ == "__main__":
    main()