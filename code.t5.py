print("1_ Meters to centimeters")
print("2_ Kilograms to grams")
print("3_ Hour to minute")
print("4_ Centimeters to inches")

print("")

Choose = int(input("Select the unit conversion you want to use: "))

print("")

if Choose == 1:
    Meters = float(input("Enter the amount you want to convert: "))

    print("")

    Centimeters = Meters * 100
    print(f"The converted value is: {Centimeters} cm")

    print("")

elif Choose == 2:
    Kilograms = float(input("Enter the amount you want to convert: "))

    print("")

    grams = Kilograms * 1000
    print(f"The converted value is: {grams} gr")

    print("")

elif Choose == 3:
    hour = float(input("Enter the amount you want to convert: "))

    print("")

    minute = hour * 60
    print(f"The converted value is: {minute} min")

    print("")

elif Choose == 4:
    Centimeters = float(input("Enter the amount you want to convert: "))

    print("")

    inch = Centimeters / 2.54
    print(f"The converted value is: {inch} ")

    print("")

else:
    print("Invalid number entered.")
