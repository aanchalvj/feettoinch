feet_inches = input("Enter feet and inches: ")
# feet, inches = feet_inches.split(" ")
# feet = int(feet)
# inches = int(inches)
# print(feet, inches)
# meters = feet * inches
# print(meters)
from functions import convert,meters
feet_inches_tuple = convert(feet_inches)
result = meters(feet_inches_tuple[0], feet_inches_tuple[1])

print("Height in meters:",result)
if result < 1:
    print("kid is too small")
else:
    print("kid can enjoy the ride")