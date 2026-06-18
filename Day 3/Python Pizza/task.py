print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
bill = 0
if size == "S":
    bill = 15
elif size == "M":
    bill = 20
elif size == "L":
    bill = 25
else:
    print("Sorry, I don't understand your size.")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
if pepperoni == "Y":
    if size == "S":
        bill += 2
    if size == "M":
        bill += 3
    if size == "L":
        bill += 3
elif pepperoni == "N":
    bill += 0
else:
    print("Sorry, I don't understand what you want.")
extra_cheese = input("Do you want extra cheese? Y or N: ")
if extra_cheese == "Y":
    bill += 1
elif extra_cheese == "N":
    bill +=0
else:
    print("Sorry, I don't understand what you want.")
print(f"Your final bill is: ${bill}.")