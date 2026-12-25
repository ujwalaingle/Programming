# Write a program which accepts a number and prints that many numbers starting from 1

def GetNums(num):
    numRange = []

    for i in range(1,num + 1):
        numRange.append(i)

    return numRange

def main():
    No = int(input("Enter a number : "))

    result = GetNums(No)

    print(result)

if __name__ == "__main__":
    main()