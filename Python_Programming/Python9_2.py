# Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number

def ChkGreater():
    No1 = float(input("Enter first number : "))
    No2 = float(input("Enter second number : "))

    if (No1 > No2):
        print(f"{No1} is the greater number")
    else:
        print(f"{No2} is the greater number")

def main():
    ChkGreater()

if __name__ == "__main__":
    main()