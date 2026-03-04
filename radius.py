import math
pi=3.14
while True:
    radius=(input("Enter the radius of the circle: "))
    if radius.isdigit():
        radius=int(radius)
        area=pi*radius**2
        print(f"The area of the cirlce is: {area}")
    else:
        print("Please enter the raidus!")