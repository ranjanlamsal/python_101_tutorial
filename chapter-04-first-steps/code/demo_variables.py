# Chapter 4.3 demo: variables
# Run:  python demo_variables.py   (macOS/Linux: python3 demo_variables.py)

# Create variables: name = value
student_name = "Sita"
age = 19
height_m = 1.58
is_student = True

# Use them (no quotes around the variable name!)
print("Name:", student_name)
print("Age:", age)
print("Height (m):", height_m)
print("Student?", is_student)

print()

# Change a variable: the new value replaces the old one
score = 10
print("Score:", score)       # 10
score = 25
print("Score:", score)       # 25

# Use the old value to make the new one (right side first, then store)
score = score + 5
print("Score:", score)       # 30

print()

# Variables make programs easy to change: edit these two lines and run again
momo_price = 150
plates = 3
print("Bill for", plates, "plates: Rs", momo_price * plates)
