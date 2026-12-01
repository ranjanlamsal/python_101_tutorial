# Chapter 4 — First Steps: Values, Variables & Input/Output

Now you start **writing real Python**. By the end of this chapter your programs can show information, remember values, ask the user questions, and calculate with the answers, all in Python's **Input → Process → Output** pattern from Chapter 1.

> **Start of class:** follow your daily Git routine first (`git checkout main` → `git pull upstream main` → `git push origin main` → `git checkout -b day<N>_<yourname>`). See [Chapter 3.4](../chapter-03-git-and-github/04-class-routine.md).

## Learning objectives

By the end of this chapter you should be able to:

1. Show text and numbers with **`print()`**, and leave **comments** with `#`.
2. Name the four basic **data types**, `int`, `float`, `str` and `bool`, and check a value's type with **`type()`**.
3. Create and update **variables**, following Python's naming rules and `snake_case` style.
4. Ask the user for information with **`input()`**.
5. Convert values with **`int()`**, **`float()`** and **`str()`**, and explain why `input()` needs it.
6. Read an **error message** from the bottom up, and fix `SyntaxError`, `NameError`, `TypeError`, `ValueError` and `IndentationError`.

## Read in this order

| # | Section | Key ideas | Demo code |
|---|---|---|---|
| 4.1 | [Talking to the Screen: `print()` and Comments](./01-print-and-comments.md) | `print()`, commas, quotes, `\n`, `#` | [`demo_print.py`](./code/demo_print.py) |
| 4.2 | [Values and Data Types](./02-values-and-types.md) | `int`, `float`, `str`, `bool`, `type()` | [`demo_types.py`](./code/demo_types.py) |
| 4.3 | [Variables](./03-variables.md) | `=`, updating, naming rules, `snake_case` | [`demo_variables.py`](./code/demo_variables.py) |
| 4.4 | [Input and Type Conversion](./04-input-and-conversion.md) | `input()`, `int()`, `float()`, `str()` | [`demo_input.py`](./code/demo_input.py) |
| 4.5 | [Reading Error Messages](./05-reading-errors.md) | tracebacks, the five first errors | [`demo_errors.py`](./code/demo_errors.py) |
| ✍️ | [Practice exercises](./exercises/README.md) | five exercises + a mini project | [`exercises/`](./exercises/) |

Run any file from the repository folder, for example:

```bash
python chapter-04-first-steps/code/demo_print.py
```

(macOS/Linux: `python3`.)

## Key vocabulary

| Term | Meaning |
|---|---|
| **Function** | A ready-made piece of code that does one job, used with brackets: `print()`, `input()`, `type()` |
| **String (`str`)** | Text, written inside quotes |
| **Integer (`int`)** | A whole number |
| **Float (`float`)** | A number with a decimal point |
| **Boolean (`bool`)** | `True` or `False` |
| **Variable** | A name that refers to a value: `age = 19` |
| **Assignment** | Storing a value in a variable with `=` |
| **Type conversion** | Turning a value into another type: `int("19")` → `19` |
| **Comment** | A note for humans, starting with `#`; Python ignores it |
| **Traceback** | Python's error message, showing where and why the program stopped |

## Cheat sheet

```python
print("Hello", name)          # show things; commas add spaces
# a comment                   # ignored by Python
type(3.5)                     # <class 'float'>
age = 19                      # create a variable
age = age + 1                 # update it
name = input("Name? ")        # always gives a str
age = int(input("Age? "))     # convert to a whole number
price = float(input("Price? "))  # convert to a decimal number
str(19)                       # "19"
```

## Your notes

Write your own notes for this chapter in [`my_notes.md`](./my_notes.md). It's your file: your instructor will never change it, so it can't cause a conflict when you pull new content.

## Done when…

- All five demo files run, and you can explain each line to a classmate.
- Exercises 1–5 run without errors, and the mini project prints a receipt.
- Your work is **committed, pushed** on your day branch, and **merged** into `main`.
