# Write a program which accepts a number and prints count of digits in that number

def CountDigits(No):
    iDigit = 0
    count = 0

    while (No != 0):
        iDigit = int(No % 10)
        count = count + 1
        No = int(No / 10)

    return count

def main():
    No = int(input("Enter a number : "))

    result = CountDigits(No)

    print("Count of digits : ", result)

if __name__ == "__main__":
    main()