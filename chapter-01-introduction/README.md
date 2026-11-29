# Chapter 1 — How Computers & Programs Work

Before we write a single line of Python, we need a picture of what's going on inside the machine. This chapter has **no coding** — just ideas. They will make everything after it much easier to understand.

## Learning objectives

By the end of this chapter you should be able to:

1. Describe a computer using the **Input → Process → Output → Storage** model.
2. Explain the job of the **CPU, RAM and storage**.
3. Explain why computers use **binary**, and what bits and bytes are.
4. Convert small numbers between **decimal, binary and hexadecimal**.
5. Explain how **text, images and sound** are stored as numbers.
6. Describe how a computer **communicates** — internally, with you, and over a network.
7. Explain what a **program** is and how it is written, stored and executed.
8. Explain **syntax**, and the difference between a **compiler** and an **interpreter**.
9. Give reasons for learning programming and for choosing **Python**.

## Read in this order

| # | Section | Key ideas |
|---|---|---|
| 1.1 | [How a Computer Works](./01-how-computers-work.md) | IPO model, CPU/RAM/storage, bits & bytes, how computers communicate |
| 1.2 | [Number Systems & How Data is Stored](./02-number-systems-and-data.md) | decimal, binary, hex, ASCII/Unicode, pixels |
| 1.3 | [What is a Program?](./03-what-is-a-program.md) | algorithm vs program, write → store → execute, syntax, compiler vs interpreter |
| 1.4 | [Why Programming? Why Python?](./04-why-programming-and-python.md) | career scope, why Python |

## Code

| File | What it shows |
|---|---|
| [`code/number_systems.py`](./code/number_systems.py) | Converts numbers between decimal, binary and hex, and shows how text is stored as numbers. **Run it after Chapter 2** (once Python is installed). |

## Key vocabulary

| Term | Meaning |
|---|---|
| **CPU** | The "brain" — carries out instructions |
| **RAM** | Fast, temporary memory for what's being worked on now (cleared when power is off) |
| **Storage** | Permanent memory: SSD or hard disk |
| **Bit** | A single 0 or 1 |
| **Byte** | 8 bits |
| **Binary** | Base-2 number system (digits 0, 1) |
| **Hexadecimal** | Base-16 number system (digits 0–9, A–F); 1 hex digit = 4 bits |
| **Encoding** | An agreed table that maps characters to numbers (ASCII, Unicode/UTF-8) |
| **Protocol** | Agreed rules for how devices communicate (e.g. HTTP) |
| **Program** | A set of instructions for the computer |
| **Algorithm** | The step-by-step plan for solving a problem |
| **Source code** | The program text a human writes |
| **Syntax** | The grammar rules of a programming language |
| **Compiler** | Translates a whole program to machine code before it runs |
| **Interpreter** | Reads and runs a program step by step — Python uses one |

## Practice (after class)

1. Convert to binary: `7`, `20`, `64`, `100`.
2. Convert to decimal: `1111`, `100000`, `0x1F`, `0xA0`.
3. Write your first name in ASCII decimal codes (capital first letter, rest small). Hint: `A` = 65, `a` = 97.
4. Write the algorithm (in plain English, numbered steps) for: *"Find the largest of three numbers."*
5. In 3–4 sentences, explain to a friend who has never studied computers what happens when they run a Python program.

<details>
<summary><b>Answers to 1–2</b></summary>

1. `7` = `111`, `20` = `10100`, `64` = `1000000`, `100` = `1100100`
2. `1111` = 15, `100000` = 32, `0x1F` = 31, `0xA0` = 160

</details>
