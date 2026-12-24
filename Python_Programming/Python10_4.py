# Write a program which accepts one number and prints all even numbers till that number

def GetEven(num):
    evenList = []

    for i in range(1, num + 1):
        if (i % 2 == 0):
            evenList.append(i)

    return evenList

def main():
    No = int(input("Enter a number : "))

    result = GetEven(No)

    print(result)

if __name__ == "__main__":
    main()