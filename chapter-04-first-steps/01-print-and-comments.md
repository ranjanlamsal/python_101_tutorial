# 4.1 — Talking to the Screen: `print()` and Comments

> **Goal of this section:** show text and numbers on the screen with `print()`, and leave notes in your code with comments.

---

## 4.1.1 Your first instruction: `print()`

You already used `print()` in Chapter 2. Let's look at it properly.

```python
print("Namaste, Kathmandu!")
```

```
Namaste, Kathmandu!
```

- `print` is a **function**: a ready-made piece of code that does one job. Its job is to show something on the screen.
- The **round brackets** `( )` hold what you give to the function.
- The **quotes** `" "` mark **text**. Everything between them is shown exactly as written.

### 💡 Analogy — A loudspeaker

`print()` is the loudspeaker of your program. Whatever you put in the brackets, the program "announces" in the terminal.

### 🔴 LIVE DEMO — `code/demo_print.py`

Open the file, read it, then run it (Windows: `python`, macOS/Linux: `python3`):

```bash
python chapter-04-first-steps/code/demo_print.py
```

### Printing more than one thing

Separate items with **commas**. Python puts a space between them:

```python
print("Price of a plate of momo:", 150, "rupees")
```

```
Price of a plate of momo: 150 rupees
```

### Text with quotes inside

Use one kind of quote outside and the other kind inside:

```python
print("Ram said, 'Let's learn Python'")
print('She replied, "Okay!"')
```

### An empty line

```python
print()
```

`print()` with nothing inside prints an empty line, which is useful for spacing your output.

### Special characters: `\n` and `\t`

| Write | Means | Example | Output |
|---|---|---|---|
| `\n` | new line | `print("Line 1\nLine 2")` | two lines |
| `\t` | tab (a wide space) | `print("Name:\tSita")` | `Name:    Sita` |

---

## 4.1.2 Comments: notes for humans

A **comment** starts with `#`. Python **ignores** everything after `#` on that line.

```python
# This program prints a greeting for our class
print("Welcome to Python 101!")   # this part is ignored too
```

Comments are for **people**, not for the computer: your classmates, your instructor, and you in two weeks, when you have forgotten why you wrote something.

Good comments explain **why** or **what a block does**:

```python
# Ask the user for their name so we can greet them personally
```

Not-so-useful comments repeat the code:

```python
print("Hi")   # prints Hi   ← we can already see that
```

### Turning code off for a moment

Put `#` in front of a line to "switch it off" without deleting it. Programmers call this **commenting out**:

```python
print("This runs")
# print("This does not run")
```

> 💡 In VS Code, select lines and press **Ctrl + /** (Mac: **Cmd + /**) to comment or uncomment them all at once.

---

### ⚠️ Common Pitfalls

- **Missing quotes:** `print(Hello)` → `NameError: name 'Hello' is not defined`. Without quotes, Python thinks `Hello` is a name it should know (more in 4.3).
- **Mixed quotes:** `print("Hello')` → `SyntaxError`. Open and close with the **same** kind of quote.
- **Capital P:** `Print("Hi")` → `NameError`. Python is case-sensitive: it's always `print`.
- **Missing bracket:** `print("Hi"` → `SyntaxError: '(' was never closed`.
- **Smart quotes from Word or WhatsApp:** `“Hello”` (curly quotes) is not the same as `"Hello"`. Type quotes in VS Code, don't paste them from a document.

### ✅ Self-Check

1. What does this print? `print("A", "B", "C")`
2. What is wrong with `print('It's raining')`?
3. Will Python run the line `# print("secret")`?
4. Write one `print()` that shows your name on one line and your college on the next.

<details>
<summary><b>Answer</b></summary>

1. `A B C` (commas add spaces).
2. The `'` in `It's` ends the text early. Use double quotes outside: `print("It's raining")`.
3. No, it's a comment.
4. `print("Sita Sharma\nSouthwestern College")`

</details>

---

**Next:** [4.2 — Values and Data Types →](./02-values-and-types.md)
