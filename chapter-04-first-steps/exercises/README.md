# Chapter 4 — Practice Exercises

Do these on **your day branch**. Open each `.py` file, read the instructions at the top, and write your code under `# TODO`. Run each one:

```bash
python chapter-04-first-steps/exercises/ex1_business_card.py
```

(macOS/Linux: `python3`.) Commit and push when you finish each exercise, as in the class routine.

| # | File | Practises |
|---|---|---|
| 1 | [`ex1_business_card.py`](./ex1_business_card.py) | `print()`, `\n`, comments |
| 2 | [`ex2_type_detective.py`](./ex2_type_detective.py) | the four types, `type()` |
| 3 | [`ex3_pocket_money.py`](./ex3_pocket_money.py) | creating and updating variables |
| 4 | [`ex4_age_calculator.py`](./ex4_age_calculator.py) | `input()`, `int()` |
| 5 | [`ex5_fix_the_bugs.py`](./ex5_fix_the_bugs.py) | reading error messages |
| ⭐ | [`mini_project_tea_shop.py`](./mini_project_tea_shop.py) | everything in this chapter |

Try each one honestly before opening an answer. A wrong attempt teaches you more than a copied answer.

---

<details>
<summary><b>Answer — Exercise 1</b></summary>

```python
# Prints my business card
print("==============================")
print("Sita Sharma\nBSc CSIT, Southwestern College")
print("Kathmandu, Nepal")
print("Loves: momo and cricket")
print("==============================")
```

</details>

<details>
<summary><b>Answer — Exercise 2</b></summary>

`42` int · `42.0` float · `"42"` str · `-3` int · `"True"` str · `False` bool · `10 / 2` float (`5.0`, because `/` always gives a float) · `"Py" * 2` str (`"PyPy"`).

```python
print(type(42))
print(type(42.0))
print(type("42"))
print(type(-3))
print(type("True"))
print(type(False))
print(type(10 / 2))
print(type("Py" * 2))
```

</details>

<details>
<summary><b>Answer — Exercise 3</b></summary>

```python
money = 1000
print("Start:", money)

book_price = 350
money = money - book_price
print("After book:", money)

gift = 500
money = money + gift
print("After uncle's gift:", money)

tea_price = 40
money = money - tea_price
print("After tea:", money)
```

</details>

<details>
<summary><b>Answer — Exercise 4</b></summary>

```python
name = input("Your name: ")
age = int(input("Your age in years: "))

print("Hi " + name + "! You are about", age * 12, "months old,")
print("about", age * 365, "days old,")
print("and next year you will be", age + 1)
```

</details>

<details>
<summary><b>Answer — Exercise 5</b></summary>

The five bugs: `maths` is not converted to a number · a missing `)` at the end of the `science` line · `Science` with a capital S · `Print` with a capital P · a missing closing `"` after `in total`.

```python
student = input("Student name: ")
maths = int(input("Maths marks: "))
science = int(input("Science marks: "))

total = maths + science
print(student, "scored", total, "in total")
```

</details>

<details>
<summary><b>Answer — Mini project</b></summary>

```python
# Tea shop bill: asks for the order and prints a receipt

customer = input("Customer name: ")
tea_price = float(input("Price of one tea (Rs): "))
tea_cups = int(input("How many cups of tea? "))
samosa_price = float(input("Price of one samosa (Rs): "))
samosas = int(input("How many samosas? "))

tea_total = tea_price * tea_cups
samosa_total = samosa_price * samosas
total = tea_total + samosa_total

print("======== Sita's Tea Corner ========")
print("Customer:", customer)
print("Tea     :", tea_cups, "x Rs", tea_price, "= Rs", tea_total)
print("Samosa  :", samosas, "x Rs", samosa_price, "= Rs", samosa_total)
print("-----------------------------------")
print("Total   : Rs", total)

# Stretch goal: 13% VAT
vat = total * 0.13
grand_total = total + vat
print("VAT 13% : Rs", vat)
print("Grand total: Rs", grand_total)
print("===================================")
```

With some prices you may see long decimals, the same way `0.1 + 0.2` prints `0.30000000000000004`. That's normal: computers store decimals in binary (Chapter 1!). In Chapter 7 you'll learn to round them neatly.

</details>
