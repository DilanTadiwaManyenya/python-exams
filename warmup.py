# Tip Calculator

bill = float(input("Enter total bill amount"))
people = int(input("Enter number of people"))

tip = bill * 0.5
total = bill + tip
per_person = total / people

print("Tip amount", total)
print("Total bill(with tip):",total)
print("Each person pays:", per_person)


