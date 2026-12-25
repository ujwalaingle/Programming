# Write a program which accepts a number and prints its binary equivalent

def GetBinary(num):
    binary = ""

    if (num == 0):
        binary == "0"
    else:
        while num != 0:
            iDigit = int(num % 2)
            binary = str(iDigit) + binary
            num = int(num / 2)

    return binary

def main():
    No = int(input("Enter a number : "))

    result = GetBinary(No)

    print("Binary : ", result)

if __name__ == "__main__":
    main()