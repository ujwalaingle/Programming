# Write a program which accepts one number and prints the sum of first N natural numbers

def SumNatural(num):

    total = 0

    for i in range(1,num + 1):
        total = total + i

    return total

def main():
    No = int(input("Enter a number : "))

    result = SumNatural(No)

    print("Sum of N natural numbers : ", result)

if __name__ == "__main__":
    main()