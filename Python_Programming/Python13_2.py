# Write a program which accepts raduis of a circle and prints area of circle

def main():
    radius = int(input("Enter radius of circle : "))

    area = lambda radius,pi=3.14 : pi * radius * radius

    print("Area of circle is : ", area(radius))

if __name__ == "__main__":
    main()