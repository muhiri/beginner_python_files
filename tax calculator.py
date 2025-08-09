income = float(input("What is the citizen's income? "))
print("You have entered ",income, "Thalers")
if income < 85528 :
    tax = income * 0.18 - 556.02
elif income > 85528 :
    tax = 14839.02 + 0.32*(income - 85528)
if tax < 0 : tax = 0
tax = round(tax,0)
print("The citizen's tax is", tax,"thalers")