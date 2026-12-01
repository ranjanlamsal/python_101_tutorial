# Chapter 4.4 demo: input() and type conversion — a momo bill
# Run:  python demo_input.py   (macOS/Linux: python3 demo_input.py)

print("Welcome to Python Momo House!")

# input() always gives back TEXT, so we convert it before doing maths
price = int(input("Price of one plate (Rs): "))
plates = int(input("How many plates? "))

total = price * plates

print("-------------------------")
print("Plates:", plates)
print("Total : Rs", total)

# Try this: remove int( ) from the price line and run again.
# What happens? Which error do you get, and why?
