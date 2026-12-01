# 4.2 — Values and Data Types

> **Goal of this section:** know the four basic kinds of values in Python (`int`, `float`, `str`, `bool`) and find out any value's type with `type()`.

---

## 4.2.1 Every value has a type

Remember Chapter 1: the bits `01000001` can be the number **65** or the letter **A**. The bits alone don't say which. The program has to know **how to read them**.

Python solves this by giving every value a **type**. The type decides what the value means and what you can do with it.

| Type | Name | What it holds | Examples |
|---|---|---|---|
| `int` | integer | whole numbers | `0`, `25`, `-7`, `2026` |
| `float` | floating-point number | numbers with a decimal point | `3.14`, `0.5`, `-2.0`, `150.75` |
| `str` | string | text, inside quotes | `"Kathmandu"`, `'A'`, `"2026"`, `""` |
| `bool` | Boolean | yes/no, true/false | `True`, `False` |

### 💡 Analogy — Containers in a kitchen

You keep rice in a sack, milk in a jug and eggs in a tray. Each container suits one kind of thing. Python types work the same way: **numbers** go in `int` or `float`, **text** goes in `str`, and **yes/no** answers go in `bool`.

---

## 4.2.2 Asking Python: `type()`

`type()` tells you the type of any value.

### 🔴 LIVE DEMO — Python as a calculator (the REPL)

Open a terminal and type `python` (macOS/Linux: `python3`). You'll see `>>>`. Type each line and press Enter:

```python
>>> type(25)
<class 'int'>
>>> type(25.0)
<class 'float'>
>>> type("25")
<class 'str'>
>>> type(True)
<class 'bool'>
```

Type `exit()` to leave. Then run the full demo file `code/demo_types.py`.

What to observe:
- `25`, `25.0` and `"25"` **look** similar but are three different types.
- `True` and `False` start with a **capital letter** and have **no quotes**.

---

## 4.2.3 Numbers: `int` and `float`

```python
print(10 + 5)     # 15     int + int → int
print(10 / 4)     # 2.5    division always gives a float
print(2.5 * 2)    # 5.0    float × int → float
```

You'll learn all the operators (`+ - * / // % **`) in Chapter 5. For now: `+` adds, `-` subtracts, `*` multiplies, `/` divides.

> 💡 Write numbers **without commas**: `1500000`, not `1,500,000`. A comma means "next item" to Python. If you want to group digits, use underscores: `1_500_000` is the same number.

---

## 4.2.4 Text: `str`

A string is any text in quotes: single `'...'` or double `"..."`, both are fine.

```python
print("10" + "5")   # 105    joining text, not adding numbers!
print("Ha" * 3)     # HaHaHa
```

- `+` between two strings **joins** them (programmers say **concatenate**).
- `*` with a string and a number **repeats** the string.
- `"10"` is **text that looks like a number**. Python does not do maths with it.

---

## 4.2.5 Yes or no: `bool`

A `bool` has only two values: `True` and `False`. You get them when you **compare** things:

```python
print(5 > 3)      # True
print(5 == 3)     # False  (== asks "is it equal?")
```

`bool` becomes very important in Chapter 5, when programs start **making decisions**.

---

### ⚠️ Common Pitfalls

- **`"5"` is not `5`.** `"5" + 5` gives a `TypeError`. Text and numbers don't mix with `+`. (4.4 shows how to convert.)
- **`true` instead of `True`** → `NameError`. Booleans need a capital first letter.
- **Commas in numbers:** `print(1,000)` prints `1 0`, because Python sees two numbers, 1 and 0.

### ✅ Self-Check

What is the type of each value?

1. `-12`
2. `"-12"`
3. `0.0`
4. `False`
5. `"False"`
6. What does `print("3" + "4")` show? And `print(3 + 4)`?

<details>
<summary><b>Answer</b></summary>

1. `int` 2. `str` 3. `float` 4. `bool` 5. `str` (it's in quotes)
6. `34` (text joined) and `7` (numbers added).

</details>

### 🚀 Going Further

- Python has a special value **`None`**, meaning "nothing here yet". Try `type(None)`.
- Very large or small floats are written with `e`: `3e8` means 3 × 10⁸ (`300000000.0`).

---

**Next:** [4.3 — Variables →](./03-variables.md)
