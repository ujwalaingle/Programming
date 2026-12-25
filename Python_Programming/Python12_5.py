# Write a program which accepts a number and prints that many numbers in reverse order

def GetRevNums(num):
    revNums = []

    for i in range(num, 0, -1):
        revNums.append(i)

    return revNums

def main():
    No = int(input("Enter a number : "))

    result = GetRevNums(No)

    print(result)

if __name__ == "__main__":
    main()