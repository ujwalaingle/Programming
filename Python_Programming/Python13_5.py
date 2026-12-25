# Write a program which accepts marks and displays grade
# >= 75 - Distinction, >= 60 - First Class, >= 50 - Second Class, < 50 - Fail

def CalculateGrade(marks):

    grade = ""
    if (marks >= 75):
        grade = "Distinction"
    elif (marks < 75 and marks >= 60):
        grade = "First Class"
    elif (marks < 60 and marks >= 50):
        grade = "Second Class"
    else:
        grade = "Fail"

    return grade

def main():
    No = int(input("Enter marks : "))

    result = CalculateGrade(No)

    print("Result : ", result)

if __name__ == "__main__":
    main()