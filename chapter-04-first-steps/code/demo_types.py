# Chapter 4.2 demo: values and their types
# Run:  python demo_types.py   (macOS/Linux: python3 demo_types.py)

# The four basic types
print(25, type(25))            # int
print(25.0, type(25.0))        # float
print("25", type("25"))        # str: text that looks like a number
print(True, type(True))        # bool

print()

# Numbers do maths
print("10 + 5  =", 10 + 5)     # 15
print("10 / 4  =", 10 / 4)     # 2.5   (division always gives a float)
print("2.5 * 2 =", 2.5 * 2)    # 5.0

print()

# Text joins and repeats
print("10" + "5")              # 105   (joined, not added!)
print("Ha" * 3)                # HaHaHa

print()

# Comparisons give a bool
print(5 > 3)                   # True
print(5 == 3)                  # False

# Big numbers: use underscores to group digits, never commas
population = 1_500_000
print(population)              # 1500000
