"""
Chapter 1 demo — number systems and how text is stored.

Run it (after installing Python in Chapter 2):
    Windows:        python number_systems.py
    macOS / Linux:  python3 number_systems.py

Don't worry about understanding every line yet — by Chapter 7 you will.
For now, just run it and compare the output with your hand calculations.
"""

print("=" * 50)
print("1) DECIMAL -> BINARY and HEXADECIMAL")
print("=" * 50)
for number in [5, 13, 25, 45, 182, 255]:
    print(f"{number:>5}  ->  binary {bin(number):>12}   hex {hex(number):>6}")

print()
print("=" * 50)
print("2) BINARY / HEX -> DECIMAL")
print("=" * 50)
print("binary 101101 =", int("101101", 2))
print("binary 1101   =", int("1101", 2))
print("hex    B6     =", int("B6", 16))
print("hex    2F     =", int("2F", 16))
print("Python understands these directly too: 0b101101 =", 0b101101, "and 0x2D =", 0x2D)

print()
print("=" * 50)
print("3) TEXT IS STORED AS NUMBERS")
print("=" * 50)
for character in ["A", "B", "a", "0", " ", "क", "😀"]:
    code = ord(character)                  # the character's number (Unicode)
    stored = character.encode("utf-8")     # the bytes actually stored (UTF-8)
    as_bits = " ".join(f"{byte:08b}" for byte in stored)
    print(f"{character!r:>5}  number {code:>6}   {len(stored)} byte(s): {as_bits}")

print()
print("=" * 50)
print("4) A WORD, BYTE BY BYTE")
print("=" * 50)
word = "Hi"
for character in word:
    print(f"{character} -> {ord(character):>3} -> {ord(character):08b}")

print()
print("=" * 50)
print("5) A COLOUR IN HEX: #FF5733")
print("=" * 50)
colour = "FF5733"
red, green, blue = int(colour[0:2], 16), int(colour[2:4], 16), int(colour[4:6], 16)
print(f"Red = {red}, Green = {green}, Blue = {blue}")
