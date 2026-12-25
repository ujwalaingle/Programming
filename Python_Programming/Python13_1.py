# Write a program which accepts length and width of a rectangle and prints its area
        
def main():
    value1 = int(input("Enter length of rectangle : "))
    value2 = int(input("Enter width of rectangle : "))

    area = lambda length,width : length * width

    print("Area of rectangle is : ", area(value1,value2))

if __name__ == "__main__":
    main()