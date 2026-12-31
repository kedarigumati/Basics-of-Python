
units = int(input("Enter the electricity units consumed: "))

if units <= 200:
    bill = units * 0.50

elif units <= 400:
    bill = (units * 0.65) + 100

elif units <= 600:
    bill = (units * 0.80) + 200

else:
    bill = (units * 1.25) + 425

print("Total Electricity Bill: ₹", bill)
a=int(input("enter"))