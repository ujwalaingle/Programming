# Write a program which accepts a number and prints its factors

def GetFactors(num):

    factors = []

    for i in range(1,num + 1):
        if (num % i == 0):
            factors.append(i)

    return factors

def main():
    No = int(input("Enter a number : "))

    result = GetFactors(No)

    print(result)

if __name__ == "__main__":
    main()