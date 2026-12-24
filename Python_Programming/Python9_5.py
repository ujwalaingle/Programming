# Write a program which accepts a number and checks whether it is divisible by 3 and 5

def ChkDivisible():
    No = int(input("Enter a number : "))

    if ((No % 3 == 0) and (No % 5 == 0)):
        print("Number is divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")

def main():
    ChkDivisible()

if __name__ == "__main__":
    main()