# Write a program which accepts a number and checks whether is prime or not

def ChkPrime(num):
    if (num <= 1):
        return False

    for i in range(2,num):
        if num % i == 0:
            return False

    return True

def main():
    No = int(input("Enter a number : "))

    isPrime = ChkPrime(No)

    if (isPrime == True):
        print("It is a prime number")
    else:
        print("It is not a prime number")

if __name__ == "__main__":
    main()