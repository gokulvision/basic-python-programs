def rectangle_area():
    length = float(input("enter length of rectangle: "))
    breadth = float(input("enter breadth of rectangle:"))
    return length * breadth 

def square_area():
    side = float(input("enter side of the square:"))
    return side * side 

def triangle_area():
    base = float(input("enter base of the triangle:"))
    height = float(input("enter height:"))
    return 0.5 * base * height

print("choose the shape:")
print("1. rectangle")
print("2. square")
print("3. triangle")

choice = input("enter your choice in (1/2/3):")

if choice == "1":
    print("area of rectangle is:", rectangle_area())

elif choice == "2":
    print("area of square is:", square_area())

elif choice == "3":
    print("area of triangle is:", triangle_area())
else:
    print("Invalid choice! Please run the program again.")
