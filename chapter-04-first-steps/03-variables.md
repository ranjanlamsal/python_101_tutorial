# 4.3 — Variables: Giving Values a Name

> **Goal of this section:** store values in variables, change them, and choose good, valid names.

---

## 4.3.1 What is a variable?

A **variable** is a **name** that refers to a value, so you can use the value again later.

```python
name = "Sita"
age = 19
height = 1.58
is_student = True
```

Read `=` as **"is set to"** or **"gets"**, not "equals":

> `age = 19` → "age **gets** 19"

### 💡 Analogy — A labelled jar

A variable is a jar with a **label** on it. The label is the name (`age`). Inside the jar is the value (`19`). Whenever you say the label, Python looks inside the jar.

```python
print(name)           # Sita
print(age + 1)        # 20
print("Name:", name)  # Name: Sita
```

Notice: `print(name)` has **no quotes**. With quotes, `print("name")` prints the word *name*, not what is inside the jar.

---

## 4.3.2 Changing a variable

You can put a new value in the same jar. The old value is replaced.

```python
score = 10
print(score)      # 10
score = 25
print(score)      # 25
score = score + 5
print(score)      # 30
```

`score = score + 5` means: take the **current** value of `score`, add 5, and store the result back in `score`. Python always works out the **right side first**, then stores it on the left.

### 🔴 LIVE DEMO — `code/demo_variables.py`

Run it and follow the comments. Then change some values and run it again.

---

## 4.3.3 Naming rules (Python enforces these)

| Rule | ✅ Valid | ❌ Invalid |
|---|---|---|
| Letters, digits and `_` only | `total_price`, `item2` | `total-price`, `total price`, `price$` |
| Must **not start** with a digit | `day4` | `4day` |
| Case-sensitive | `Name` and `name` are **two different** variables | |
| Not a Python **keyword** | `my_class` | `class`, `if`, `for`, `True`, `import` |

Breaking a rule gives a `SyntaxError`.

## 4.3.4 Naming style (good habits)

Python programmers write variable names in **`snake_case`**: all lowercase, words joined by `_`.

| Good | Works, but avoid | Why |
|---|---|---|
| `student_name` | `studentName`, `StudentName` | Python style is snake_case |
| `momo_price` | `x`, `a1` | Says what it holds |
| `total_marks` | `tm` | Readable months later |

> 💡 A good name makes a comment unnecessary. `price_in_rupees = 150` explains itself.

---

### ⚠️ Common Pitfalls

- **Using a variable before creating it** → `NameError: name 'totl' is not defined`. Often a **typo** (`totl` vs `total`).
- **Reversed assignment:** `19 = age` → `SyntaxError`. The **name goes on the left**.
- **Quotes around the name:** `print("age")` prints the word *age*. Use `print(age)`.
- **Case mistakes:** you created `Name` but used `name`.

### ✅ Self-Check

1. Which names are valid? `first_name`, `2nd_place`, `my-age`, `_count`, `for`, `totalMarks`
2. What does this print?
   ```python
   x = 5
   x = x * 2
   x = x + 1
   print(x)
   ```
3. What is the difference between `print("city")` and `print(city)`?

<details>
<summary><b>Answer</b></summary>

1. Valid: `first_name`, `_count`, `totalMarks` (works, though `total_marks` is better style). Invalid: `2nd_place` (starts with a digit), `my-age` (has `-`), `for` (keyword).
2. `11` (5 → 10 → 11).
3. `print("city")` prints the text *city*. `print(city)` prints the value stored in the variable `city` (or gives a `NameError` if it doesn't exist).

</details>

### 🚀 Going Further

- Several variables in one line: `a, b = 1, 2`. Swap them: `a, b = b, a`.
- Ask Python for the full keyword list:
  ```python
  import keyword
  print(keyword.kwlist)
  ```

---

**Next:** [4.4 — Input and Type Conversion →](./04-input-and-conversion.md)
