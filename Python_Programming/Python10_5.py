# Write a program which accepts a number and prints all odd numbers until that number

OddList = lambda No : (No % 2) != 0

def main():
    No = int(input("Enter a number : "))

    result = list(filter(OddList, range(1, No +1)))

    print(result)

if __name__ == "__main__":
    main()