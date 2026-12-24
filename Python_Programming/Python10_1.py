# Write a program which accepts one number and prints multiplication table of that number

def PrintTable(No):
    table = []
    
    for i in range(1,11):
        table.append(No * i)
    
    return table

def main():
    No = int(input("Enter a number : "))

    result = PrintTable(No)

    print(result)

if __name__ == "__main__":
    main()