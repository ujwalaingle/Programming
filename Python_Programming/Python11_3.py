# Write a program which accepts a number and prints the sum of its digits

def SumDigits(No):
    iDigit = 0
    sum = 0

    while(No != 0):
        iDigit = int(No % 10)
        sum = sum + iDigit
        No = int(No / 10)

    return sum

def main():
    No = int(input("Enter a number : "))

    result = SumDigits(No)

    print("Sum of digits is : ", result)

if __name__ == "__main__":
    main()