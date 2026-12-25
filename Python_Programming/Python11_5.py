# Write a program which accepts a number and checks whether it is palindrome or not

def ChkPalindrome(num):
    iDigit = 0

    originalNum = num
    reverse = 0

    while(num != 0):
        iDigit = int(num % 10)
        reverse = (reverse * 10) + iDigit
        num = int(num / 10)

    print("Reverse is : ", reverse)
    if (reverse == originalNum):
        return True
    else:
        return False

def main():
    No = int(input("Enter a number : "))

    result = ChkPalindrome(No)

    if (result == True):
        print("It is a palindrome number")
    else:
        print("It is not a palindrome number")

if __name__ == "__main__":
    main()