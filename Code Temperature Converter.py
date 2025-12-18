#Print your name
print("Your name temperature converter")
#Ask user for both temp and scale
fTemp = float(input("Enter a Temperature"))

sScale = input("Is the temp F or C")

#Use If statement to determine what scale was entered

if sScale == 'F' or sScale == 'f':
    if fTemp <= 212:
        print(f"The Celsius equivalent is {(5.0/9) * (fTemp -32):.1f}")
    elif fTemp > 212:
        print("Temp cannot be grater than 212")

elif sScale == 'C' or sScale == 'c':
    if fTemp <= 100:
        print(f" The Farenheight equivalent is {((9.0/5.0)* fTemp) +32:.1f}")
    elif fTemp > 100:
        print("Temp cannot be grater than100")

else:
    print("You must enter an f or c")
