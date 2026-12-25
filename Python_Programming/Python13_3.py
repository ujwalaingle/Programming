# Write a program which accepts a number and checks whether it is a perfect number or not

def ChkPerfect(num):
    sumFactors = 0

    for i in range(1,num):
        if (num % i == 0):
            sumFactors = sumFactors + i

    if (num == sumFactors):
        return True
                

def main():
    No = int(input("Enter a number : "))

    result = ChkPerfect(No)

    if (result == True):
        print("Perfect number")
    else:
        print("Not a perfect number")

if __name__ == "__main__":
    main()