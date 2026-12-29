print("Welcome to my share")
bill = float(input("What was the total bill? $"))
tip = int(input ("how much tip would you like to give? 10, 12, 15"))
people = int(input("how many people will split the bill? "))
bill_tip = bill * (1 + tip / 100)
total = bill_tip / people
print("Each person bill is: " + str(round(total)))