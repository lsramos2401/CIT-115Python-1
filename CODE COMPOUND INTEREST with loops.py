#Input Validation for Entered Numbers
#Validating the deposit
while True:
    sInput = input("What is the original deposit?")
    try:
        fDeposit = float(sInput)
        if fDeposit > 0:
            break
        else:
            print("Must be a positive value")

    except ValueError:
        print("Must be a valid number")


#Input Validation for Interest Rate
while True:
    sInput2 = input("What is the interest rate?")
    try:
        fRate = float(sInput2)
        if fDeposit > 0:
            break
        else:
            print("Must be a positive value")

    except ValueError:
        print("Must be a valid number")

fRatetemp = fRate / 100

fMonthlyRate = fRatetemp / 12

#Input Validation for number of months
while True:
    sInput3 = input("How many months?")
    try:
        iMonths = int(sInput3)
        if fDeposit > 0:
            break
        else:
            print("Must be a positive value")

    except ValueError:
        print("Must be a valid number")

#Input Validation for Goal amount
while True:
    sInput4 = input("What is the Goal amount?")
    try:
        fGoal = float(sInput4)
        if fGoal > 0:
            break
        else:
            print("Must be a positive value")

    except ValueError:
        print("Must be a valid number")

#Display compound interest for each month
fBalance = fDeposit
for iMonths in range(1, iMonths +1):
    fInterest = fBalance *fMonthlyRate #calculates interest for this month
    fBalance += fInterest
    print (f'Month: {iMonths} Account Balance is: ${fBalance:,.2f}')

iMonth_Goal = 0
fBalance = fDeposit
while fBalance < fGoal:
    fInterest = fBalance  * fMonthlyRate
    fBalance += fInterest
    iMonth_Goal += 1

if iMonth_Goal > 0:
    print(f'It will take: {iMonth_Goal:,} months to reach the goal $ {fGoal: ,.2f}')
