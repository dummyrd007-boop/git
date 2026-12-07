# 1st approach
ebill = float(input("Enter the e-bill: "))
amount = 0

if ebill <= 100:
    print("Free")
else:
    if ebill > 300:
        amount += (ebill - 300) * 20
        ebill = 300
    if ebill > 200:
        amount += (ebill - 200) * 10
        ebill = 200
    if ebill > 100:
        amount += (ebill - 100) * 5
    print(amount)



# 2nd approach
units = float(input("Enter the electricity units: "))

if units < 0:
    print("Invalid input. Units cannot be negative.")
elif units <= 100:
    print("Free")
elif units <= 200:
    bill = (units - 100) * 5
    print(f"Total bill: {bill}")
elif units <= 300:
    bill = (100 * 5) + (units - 200) * 10
    print(f"Total bill: {bill}")
else:
    bill = (100 * 5) + (100 * 10) + (units - 300) * 20
    print(f"Total bill: {bill}")
