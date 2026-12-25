# Write a program which accepts one character and checks whether it is a vowel or a consonent

def ChkVowel(ch):
    if ch.lower() in 'aeiou':
        return True
    else:
        return False

def main():
    char = input("Enter a character : ")

    if len(char) != 1 or not char.isalpha():
        print("Invalid Input")

    result = ChkVowel(char)

    if (result == True):
        print("It is a vowel")
    else:
        print("It is a consonant")

if __name__ == "__main__":
    main()