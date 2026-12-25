# Write a program which accepts a number and prints reverse of that number

def Reverse(num):
    iDigit = 0
    reverse = 0

    while(num != 0):
        iDigit = int(num % 10)
        reverse = (reverse * 10) + iDigit
        num = int(num / 10)

    return reverse

def main():
    No = int(input("Enter a number : "))

    result = Reverse(No)

    print("Reverse is : ", result)

if __name__ == "__main__":
    main()