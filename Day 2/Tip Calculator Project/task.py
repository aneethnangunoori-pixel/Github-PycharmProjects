print("Welcome to the tip calculator")
bill=float(input("What was the total bill? $"))
tip=float(input("How much tip would you like to give? 10, 12, or 15? "))
people=int(input("How many people to split the bill? "))
tip_as_percent=tip/100
Tip_amount=bill*tip_as_percent
bill_with_tip = bill + Tip_amount
total_amount = bill_with_tip / people
final_amount = round(total_amount, 2)
print(f"Each person should pay: ${final_amount}")