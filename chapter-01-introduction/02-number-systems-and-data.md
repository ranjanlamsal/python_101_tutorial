# 1.2 — Number Systems & How Data is Stored

> **Goal of this section:** understand decimal, binary and hexadecimal, convert small numbers between them by hand, and see how *everything* — numbers, text, images, sound — ends up stored as binary.

---

## 1.2.1 Decimal — the system you already know

We count using **10 digits**: `0 1 2 3 4 5 6 7 8 9`. That's why it's called **decimal** (base 10).

The trick that makes it work is **place value**: each position is worth **10 times** the position to its right.

```
Number:        3     4     7
Place value:  100    10     1      (10²  10¹  10⁰)
              ───   ───   ───
              300 +  40 +   7  = 347
```

You've known this since primary school. Binary and hexadecimal use **exactly the same idea** — only the base changes.

---

## 1.2.2 Binary — base 2

Binary has only **2 digits: `0` and `1`**. Each position is worth **2 times** the position to its right.

```
Place value:  128   64   32   16    8    4    2    1
              (2⁷)  (2⁶) (2⁵) (2⁴) (2³) (2²) (2¹) (2⁰)
```

> 💡 Memorise this row: **1, 2, 4, 8, 16, 32, 64, 128** — just keep doubling.

### Binary → Decimal: add up the place values where there is a `1`

Example: what is `101101` in decimal?

```
Binary:        1    0    1    1    0    1
Place value:  32   16    8    4    2    1
              ──        ──   ──        ──
              32  +  0 + 8 +  4 +  0 +  1  = 45
```

So `101101`₂ = **45**₁₀.

### Decimal → Binary: keep dividing by 2, read remainders bottom-up

Example: convert **13** to binary.

```
13 ÷ 2 = 6   remainder 1   ▲
 6 ÷ 2 = 3   remainder 0   │  read the remainders
 3 ÷ 2 = 1   remainder 1   │  from BOTTOM to TOP
 1 ÷ 2 = 0   remainder 1   │
```

Reading upward: **13**₁₀ = `1101`₂. Check: 8 + 4 + 0 + 1 = 13 ✓

**Shortcut method (subtracting place values):** for 13 — the biggest place value that fits is 8 (→ 1), 13 − 8 = 5; 4 fits (→ 1), 5 − 4 = 1; 2 doesn't fit (→ 0); 1 fits (→ 1). Result: `1101`.

### 🔴 LIVE DEMO — Binary with your fingers

Hold up your hand. Each finger is a bit: thumb = 1, index = 2, middle = 4, ring = 8, little = 16. Finger up = 1, finger down = 0.
- Show **5** → thumb + middle (1 + 4)
- Show **10** → index + ring (2 + 8)
- What's the biggest number one hand can show? (**31** = 1+2+4+8+16)

With two hands (10 bits) you can count to **1,023**!

---

## 1.2.3 Hexadecimal — base 16

Long binary numbers are hard for humans to read: `1011011000101111` — did you count that right? **Hexadecimal (hex)** is a short way to write binary.

Hex needs **16 digits**, but we only have 10 number symbols, so we borrow letters:

| Decimal | Binary | Hex | | Decimal | Binary | Hex |
|---:|---:|:---:|---|---:|---:|:---:|
| 0 | 0000 | 0 | | 8 | 1000 | 8 |
| 1 | 0001 | 1 | | 9 | 1001 | 9 |
| 2 | 0010 | 2 | | 10 | 1010 | **A** |
| 3 | 0011 | 3 | | 11 | 1011 | **B** |
| 4 | 0100 | 4 | | 12 | 1100 | **C** |
| 5 | 0101 | 5 | | 13 | 1101 | **D** |
| 6 | 0110 | 6 | | 14 | 1110 | **E** |
| 7 | 0111 | 7 | | 15 | 1111 | **F** |

**The magic:** one hex digit = exactly **4 bits**. So converting between binary and hex is easy — split the binary into groups of 4 from the right:

```
Binary:   1011 0110
Hex:        B    6       →  B6
```

And back to decimal, using place values of 16: `B6` = (11 × 16) + 6 = **182**.

Another: `2F` = (2 × 16) + 15 = **47**.

To show which base a number is in, programmers often add a prefix:

| Written as | Base | Python understands it too |
|---|---|---|
| `45` | decimal | `45` |
| `0b101101` | binary | `0b101101` → 45 |
| `0x2D` | hexadecimal | `0x2D` → 45 |

### Where you'll see hex in real life

- **Colours on websites/apps:** `#FF5733` = Red `FF` (255), Green `57` (87), Blue `33` (51) — an orange colour.
- **Error codes and memory addresses:** e.g. `0x0000007B` on a Windows crash screen.
- **MAC addresses** of network cards: `3C:22:FB:9A:10:4E`.

### Summary of the three systems

| | Decimal | Binary | Hexadecimal |
|---|---|---|---|
| Base | 10 | 2 | 16 |
| Digits | 0–9 | 0, 1 | 0–9, A–F |
| Used by | humans | the computer itself | humans *reading* computer data |

### ✅ Self-Check
1. Convert `1010` (binary) to decimal.
2. Convert `25` (decimal) to binary.
3. Convert `11111111` (binary) to hex and to decimal.
4. The colour `#00FF00` — which colour is it?

<details>
<summary><b>Answer</b></summary>

1. 8 + 0 + 2 + 0 = **10**
2. 25 = 16 + 8 + 1 → **`11001`**
3. `1111 1111` → **`FF`** → 15 × 16 + 15 = **255** (the largest number one byte can hold)
4. Red = 0, Green = 255, Blue = 0 → pure **green**

</details>

---

## 1.2.4 How everything is stored as numbers

The computer can only store binary. So **everything** must first be turned into numbers, and then those numbers into binary. The meaning comes from an agreement about how to read the bits.

### Numbers
Stored directly in binary. `45` → `00101101` (one byte).

### Text — character encoding
Each character is given a number by an agreed table.

- **ASCII** (old, English only): `A` = 65, `B` = 66, `a` = 97, `0` = 48, space = 32
- **Unicode** (modern, every language): gives a number to over a hundred thousand characters — including Devanagari and emoji. `क` is number 2325; `😀` is 128512.
- **UTF-8** is the most common way to store Unicode as bytes. English letters take 1 byte; `क` takes 3 bytes; most emoji take 4 bytes.

So the word `Hi` is stored as:

```
Character:   H          i
Number:      72         105
Binary:      01001000   01101001
```

### Images
A picture is a grid of tiny dots called **pixels**. Each pixel's colour is stored as three numbers — **Red, Green, Blue** (each 0–255, i.e. one byte each). A 12-megapixel photo has 12 million pixels × 3 bytes ≈ 36 MB before compression (formats like JPEG shrink it).

### Sound
A microphone measures the air pressure **thousands of times per second** (e.g. 44,100 times per second for music) and stores each measurement as a number.

### Programs
Even the instructions the CPU follows are stored as binary numbers — "add", "compare", "jump" each have their own code. **A program is just data that the CPU treats as instructions.**

```mermaid
flowchart LR
    A["Text, images,<br/>sound, programs"] -->|"agreed encoding<br/>(ASCII, RGB, ...)"| B["Numbers"]
    B --> C["Binary<br/>0s and 1s"]
    C --> D["Stored as<br/>electrical / magnetic<br/>states"]
```

> **Key idea:** the bits `01000001` mean nothing on their own. Read as a number, they are **65**. Read as text, they are **"A"**. *The program decides how to interpret them.* This is exactly why, in Python, every value has a **type** — you'll see this in Chapter 4.

### ⚠️ Common Pitfalls
- **Reading binary left-to-right when converting by division.** The first remainder is the *rightmost* bit — read the remainders bottom-up.
- **Forgetting that hex `A`–`F` are digits, not letters.** `1A` in hex is 26, not "one-A".
- **Thinking `"5"` (text) and `5` (number) are the same.** `"5"` is stored as character code 53; the number 5 is stored as `101`. Python treats them very differently.

### ✅ Self-Check
1. In ASCII, `A` is 65. What number is `C`? What about `c`?
2. Why does a Nepali word usually take more bytes than an English word of the same length?

<details>
<summary><b>Answer</b></summary>

1. `C` = **67** (A=65, B=66, C=67). Lower case starts at 97, so `c` = **99**.
2. In UTF-8, English letters need 1 byte each, while Devanagari characters need **3 bytes** each.

</details>

### 🚀 Going Further
After you install Python (Chapter 2), run [`code/number_systems.py`](./code/number_systems.py) — it does all of these conversions for you, so you can check your hand calculations.

---

**Next:** [1.3 — What is a Program? →](./03-what-is-a-program.md)
