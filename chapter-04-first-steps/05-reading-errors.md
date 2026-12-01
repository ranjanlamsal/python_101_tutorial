# 4.5 — Your First Errors: Reading Error Messages Calmly

> **Goal of this section:** read a Python error message, find the line it points to, and fix the five errors beginners meet most.

---

## 4.5.1 Errors are normal

Every programmer, including professionals with 20 years of experience, sees error messages **every day**. An error is not Python being angry. It's Python telling you **exactly where it got confused**.

## 4.5.2 How to read an error (a "traceback")

```
Traceback (most recent call last):
  File "/Users/sita/python_101_tutorial/chapter-04-first-steps/bill.py", line 3, in <module>
    total = price * plates
            ^^^^^
NameError: name 'price' is not defined
```

Read it **from the bottom up**:

| Part | What it tells you |
|---|---|
| `NameError` | The **kind** of error |
| `name 'price' is not defined` | **What** went wrong, in plain words |
| `line 3` | **Where**: go to that line in VS Code |
| `^^^^^` | The exact spot Python is pointing at |

### The three-step method

1. **Read the last line.** What kind of error, and what does it say?
2. **Go to the line number.** In VS Code you can click the file path in the terminal.
3. **Look at that line and the line just above it.** The real mistake is often one line earlier (a missing bracket or quote).

---

## 4.5.3 The five errors you'll meet first

### 🔴 LIVE DEMO — `code/demo_errors.py`

Each mistake in this file is commented out. Uncomment **one** broken line at a time (click it and press **Ctrl + /**, Mac: **Cmd + /**), run, read the error, then comment it out again.

> ⚠️ Don't delete only the `#`: that leaves a space at the start of the line, and you'll get an `IndentationError` instead of the error you wanted to see.

| Error | Example | What it means | Fix |
|---|---|---|---|
| `SyntaxError` | `print("Hi"` | Grammar broken: missing bracket, quote or colon | Check brackets and quotes come in pairs |
| `NameError` | `print(totl)` | Python doesn't know that name | Check spelling and capitals, and that you created the variable first |
| `TypeError` | `"Age: " + 19` | Wrong type for the job (text + number) | Convert with `str()` or `int()`, or use commas in `print` |
| `ValueError` | `int("abc")` | Right type, impossible value | Check what the user typed |
| `IndentationError` | `  print("Hi")` (extra spaces at the start) | Unexpected spaces at the start of a line | Start top-level lines at the very left edge |

> 💡 Spaces at the **start** of a line matter in Python. You'll see why in Chapter 5, where indentation is how Python groups code.

---

## 4.5.4 When there's no error but the answer is wrong

Remember **logic errors** from Chapter 1: the program runs but gives the wrong answer.

```python
price = input("Price? ")      # user types 50
print(price * 2)              # prints 5050, not 100!
```

No error message, just a wrong result. `price` is text, and text × 2 repeats it. To find logic errors:

- `print()` your variables, and their `type()`, to see what's really inside.
- Test with numbers where you **know** the right answer.

---

### ✅ Self-Check

Name the error type for each, and fix it:

1. `print("Total: " + 500)`
2. `Print("Hello")`
3. `age = int("twenty")`
4. `print("Done)`
5. `name = "Ram"` then `print(Name)`

<details>
<summary><b>Answer</b></summary>

1. `TypeError` → `print("Total:", 500)` or `print("Total: " + str(500))`
2. `NameError` → `print("Hello")`
3. `ValueError` → `int("20")`
4. `SyntaxError` → `print("Done")`
5. `NameError` (capital N) → `print(name)`

</details>

---

**Next:** [Practice exercises →](./exercises/README.md)
