def getFloatInput(p_strPrompt):
    """
    Safely gets a floating-point number from the user.
    Validates that the input is numeric and > 0.
    Returns the number as a float.
    """
    while True:
        try:
            f_value = float(input(p_strPrompt))

            if f_value <= 0:
                print("Error: Value must be greater than zero.")
            else:
                return f_value
        except ValueError:
            print("Error: Please enter a numeric value.")


def getGallonsOfPaint(f_squareFeet, f_feetPerGallon):
    """
    Returns the number of gallons needed rounded UP
    because you cannot buy part of a gallon.
    """
    import math
    return math.ceil(f_squareFeet / f_feetPerGallon)


def getLaborHours(f_laborHoursPerGallon, f_totalGallons):
    """
    Returns total labor hours as a float.
    """
    return f_laborHoursPerGallon * f_totalGallons


def getLaborCost(f_laborHours, f_laborChargePerHour):
    """
    Returns labor cost as a float.
    """
    return f_laborHours * f_laborChargePerHour


def getPaintCost(f_totalGallons, f_paintPrice):
    """
    Returns paint material cost as a float.
    """
    return f_totalGallons * f_paintPrice


def getSalesTax(str_state):
    """
    Returns sales tax rate for the given state.
    Defaults to 0 for all other states.
    """
    str_state = str_state.upper()

    if str_state == "CT":
        return 0.06
    elif str_state == "MA":
        return 0.0625
    elif str_state == "ME":
        return 0.085
    elif str_state == "NH":
        return 0.0
    elif str_state == "RI":
        return 0.07
    elif str_state == "VT":
        return 0.06
    else:
        return 0.0


def showCostEstimate(str_lastName, f_gallons, f_laborHours, f_laborCost,
                     f_paintCost, f_tax, f_totalCost):
    """
    Prints the formatted output to screen AND writes to file.
    File name format: <LastName>_PaintJobOutput.txt
    """

    str_fileName = f"{str_lastName}_PaintJobOutput.txt"

    print()
    print("Customer Last Name:", str_lastName)
    print(f"Gallons of paint: {f_gallons}")
    print(f"Hours of labor: {f_laborHours:.1f}")
    print(f"Labor charges: ${f_laborCost:,.2f}")
    print(f"Paint charges: ${f_paintCost:,.2f}")
    print(f"Tax: ${f_tax:,.2f}")
    print(f"Total cost: ${f_totalCost:,.2f}")

    #Write to output file
    with open(str_fileName, "w") as outFile:
        outFile.write("Customer Last Name: " + str_lastName + "\n")
        outFile.write(f"Gallons of paint: {f_gallons}\n")
        outFile.write(f"Hours of labor: {f_laborHours:.1f}\n")
        outFile.write(f"Labor charges: ${f_laborCost:,.2f}\n")
        outFile.write(f"Paint charges: ${f_paintCost:,.2f}\n")
        outFile.write(f"Tax: ${f_tax:,.2f}\n")
        outFile.write(f"Total cost: ${f_totalCost:,.2f}\n")

    print(f"File: {str_fileName} was created.")


def main():
    print("Paint Job Estimator")
    print("-------------------")

    #Get all numeric inputs
    f_squareFeet = getFloatInput("Enter wall space in square feet: ")
    f_paintPrice = getFloatInput("Enter paint price per gallon: ")
    f_feetPerGallon = getFloatInput("Enter feet per gallon: ")
    f_laborHoursPerGallon = getFloatInput("Enter labor hours per gallon: ")
    f_laborRate = getFloatInput("Enter labor charge per hour: ")

    #Customer last name
    str_lastName = input("Customer last name: ")

    #Get state abbreviation
    str_state = input("State job is in (CT, MA, ME, NH, RI, VT): ")

    #Perform calculations
    f_totalGallons = getGallonsOfPaint(f_squareFeet, f_feetPerGallon)
    f_totalLaborHours = getLaborHours(f_laborHoursPerGallon, f_totalGallons)

    f_laborCost = getLaborCost(f_totalLaborHours, f_laborRate)
    f_paintCost = getPaintCost(f_totalGallons, f_paintPrice)

    f_taxRate = getSalesTax(str_state)
    f_taxAmount = (f_laborCost + f_paintCost) * f_taxRate

    f_totalCost = f_laborCost + f_paintCost + f_taxAmount

    #Display and write results
    showCostEstimate(str_lastName, f_totalGallons, f_totalLaborHours,
                     f_laborCost, f_paintCost, f_taxAmount, f_totalCost)

    
main()
