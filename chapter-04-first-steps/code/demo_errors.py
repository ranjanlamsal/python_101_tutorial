# Chapter 4.5 demo: the five first errors
# Run:  python demo_errors.py   (macOS/Linux: python3 demo_errors.py)
#
# Every broken line below is commented out, so the file runs cleanly.
# Uncomment ONE broken line, run, read the error from the bottom up,
# then comment it out again and try the next one.
#
# To uncomment: click the line and press Ctrl + / (Mac: Cmd + /).
# (Deleting only the # leaves a space at the start of the line, which
#  gives an IndentationError instead of the error you want to see.)

print("The file runs. Now break it on purpose, one line at a time.")

total = 500

# 1. SyntaxError — a bracket is never closed
# print("Hi"

# 2. NameError — a typo in the variable name
# print(totl)

# 3. TypeError — text + number
# print("Total: " + total)

# 4. ValueError — this text can't become a number
# age = int("twenty")

# 5. IndentationError — unexpected spaces at the start of the line
#   print("Hello")
