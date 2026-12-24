# Write a program which accepts a number and prints cube of that number

def PrintCube():
    No = float(input("Enter a number : "))

    cube = No * No * No

    print(f"Cube of {No} is {cube}")

def main():
    PrintCube()

if __name__ == "__main__":
    main()