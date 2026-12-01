# 4.4 — Listening to the User: `input()` and Type Conversion

> **Goal of this section:** ask the user for information with `input()`, and convert their answer to a number when you need to calculate with it.

---

## 4.4.1 `input()` — ask a question, get an answer

```python
name = input("What is your name? ")
print("Namaste,", name)
```

```
What is your name? Sita
Namaste, Sita
```

1. `input()` shows the text in the brackets (the **prompt**).
2. The program **waits** until the user types something and presses **Enter**.
3. What they typed comes back as a value, which we store in a variable.

> 💡 End the prompt with a **space** (`"name? "`), so the user's answer doesn't stick to the question.

This is the **Input → Process → Output** model from Chapter 1, now in your own code.

---

## 4.4.2 The big surprise: `input()` always gives text

```python
age = input("How old are you? ")
print(age + 1)
```

```
How old are you? 19
TypeError: can only concatenate str (not "int") to str
```

Even when the user types `19`, `input()` gives you the **string** `"19"`, not the number `19`. And text + number is not allowed (4.2).

### 🔴 LIVE DEMO — Check it yourself

```python
age = input("How old are you? ")
print(type(age))     # <class 'str'>
```

---

## 4.4.3 Type conversion: `int()`, `float()`, `str()`

Convert a value to another type by "wrapping" it in the type's name:

| Function | Converts to | Example | Result |
|---|---|---|---|
| `int()` | whole number | `int("19")` | `19` |
| `float()` | decimal number | `float("150.5")` | `150.5` |
| `str()` | text | `str(19)` | `"19"` |

So the fix is:

```python
age = int(input("How old are you? "))
print("Next year you will be", age + 1)
```

Read it from the inside out: `input()` gets the text → `int()` turns it into a number → the number is stored in `age`.

### 🔴 LIVE DEMO — `code/demo_input.py`: a momo bill

```bash
python chapter-04-first-steps/code/demo_input.py
```

```
Welcome to Python Momo House!
Price of one plate (Rs): 150
How many plates? 3
-------------------------
Plates: 3
Total : Rs 450
```

Open the file and find where each value is **converted** before the multiplication.

---

## 4.4.4 When conversion fails: `ValueError`

```python
int("nineteen")    # ValueError: invalid literal for int() with base 10: 'nineteen'
int("19.5")        # ValueError, because int() wants a whole number in the text
float("19.5")      # 19.5, which works
int(19.5)          # 19, which works: int() of a float cuts off the decimal part
```

If the user types something that isn't a number, the program stops with a `ValueError`. That's fine for now. In Chapter 12 you'll learn to handle it politely.

---

## 4.4.5 Building output: commas vs `+`

```python
name = "Sita"
age = 19
print("Name:", name, "Age:", age)        # commas: mix any types ✅
print("Name: " + name + " Age: " + str(age))   # + needs all strings, so str(age)
```

For now, **commas are easier**. In Chapter 7 you'll learn **f-strings**, the neatest way of all.

---

### ⚠️ Common Pitfalls

- **Forgetting to convert** → `TypeError: can only concatenate str (not "int") to str`, or `"10" * 2` giving `1010` instead of `20`.
- **Converting the prompt instead of the answer:** `input(int("Age? "))` → wrong order. It's `int(input("Age? "))`.
- **`int()` on a decimal text:** `int("2.5")` fails. Use `float()` for prices and measurements.
- **Program "stuck"?** It's probably waiting for your input. Click in the terminal and type.

### ✅ Self-Check

1. The user types `7`. What is the type of `x` in `x = input("Number? ")`?
2. Fix: `total = input("Price? ") * 2`
3. What does `int(9.99)` give? And `float("3")`?
4. Write two lines that ask for a number of hours and print how many minutes that is.

<details>
<summary><b>Answer</b></summary>

1. `str` (`"7"`).
2. `total = float(input("Price? ")) * 2` (or `int(...)` for whole numbers).
3. `9` (decimal part is cut off, not rounded) and `3.0`.
4.
   ```python
   hours = float(input("Hours? "))
   print("Minutes:", hours * 60)
   ```

</details>

---

**Next:** [4.5 — Reading Error Messages →](./05-reading-errors.md)
