# Pizza Order Cost Calculator

# User input section
size = input("Enter pizza size (small or large): ").strip().lower()
toppings = int(input("Enter number of toppings: "))
miles = float(input("Enter delivery distance in miles: "))

# Determine base pizza cost using if-elif statements
if size == "small":
    base_cost = 8
elif size == "large":
    base_cost = 12
else:
    print("Invalid pizza size. Please enter 'small' or 'large'.")
    raise SystemExit

# Calculate toppings cost
toppings_cost = toppings * 1

# Calculate delivery fee
if miles <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (miles - 5) * 1

# Calculate total cost
total_cost = base_cost + toppings_cost + delivery_fee

# Display final result using an f-string
print(f"Total order cost: ${total_cost:.2f}")
