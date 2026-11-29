# 1.3 — What is a Program?

> **Goal of this section:** understand what a program is, how it gets from your keyboard to the CPU, what "syntax" means, and what part of the system actually reads and runs your Python code.

---

## 1.3.1 A program is a list of instructions

A **program** is a set of step-by-step instructions that tells a computer exactly what to do.

### 💡 Analogy — A recipe

| Recipe for tea | Program |
|---|---|
| 1. Boil 1 cup of water | 1. Ask the user for two numbers |
| 2. Add tea leaves and sugar | 2. Add them together |
| 3. Add milk, boil again | 3. If the total is more than 100, say "big" |
| 4. Strain into a cup | 4. Show the total on the screen |

Like a recipe, a program must be:
- **Precise** — "add some sugar" is fine for a human, but a computer needs "add 2 spoons".
- **In order** — straining before boiling gives you a bad cup of tea.
- **Complete** — the computer will never "fill in the gaps" by guessing what you meant.

The *idea* of the steps (the plan for solving the problem) is called an **algorithm**. The algorithm written in a programming language is the **program**. A collection of programs that work together — like Microsoft Word, Instagram, or Windows — is called **software**.

---

## 1.3.2 The language gap — from humans to machines

The CPU only understands **machine code**: instructions written as binary numbers. Humans can't comfortably write that. So, over the years, programmers built languages that are closer to human language.

Here is the same idea — "add 5 and 3" — at three levels:

```
High-level language (Python):      total = 5 + 3

Assembly language:                  MOV  EAX, 5
                                    ADD  EAX, 3

Machine code (what the CPU runs):   10111000 00000101 00000000 00000000 00000000
                                    10000011 11000000 00000011
```

| Level | Who reads it easily | Examples |
|---|---|---|
| **High-level** | humans | Python, Java, C++, JavaScript |
| **Assembly** | experts | x86 assembly, ARM assembly |
| **Machine code** | only the CPU | binary instructions |

**We will write high-level code.** Something else has to translate it down to machine code — that's the next section.

---

## 1.3.3 How a program is written, stored and executed

```mermaid
flowchart LR
    A["✍️ WRITE<br/>You type code<br/>in an editor<br/>(VS Code)"] --> B["💾 STORE<br/>Saved as a text file<br/>on disk<br/>(hello.py)"]
    B --> C["🔄 TRANSLATE<br/>Python interpreter<br/>reads and translates<br/>your code"]
    C --> D["⚙️ EXECUTE<br/>CPU runs the<br/>instructions<br/>(in RAM)"]
    D --> E["🖥️ OUTPUT<br/>Result appears<br/>on screen"]
```

1. **Write** — You type instructions into a code editor such as VS Code. This text is called **source code**.
2. **Store** — You save it as a file. A Python file ends with **`.py`**, e.g. `hello.py`. It's just a plain text file — you could even open it in Notepad. On disk, it's stored as bytes, like any other text (Section 1.2).
3. **Translate** — A special program reads your source code and converts it into instructions the computer can carry out.
4. **Execute** — The instructions are loaded into **RAM** and the **CPU** carries them out, one by one, extremely fast.
5. **Output** — You see the result: text on the screen, a file saved, a message sent…

---

## 1.3.4 Syntax — the grammar of a programming language

Every language has rules. In English, "I eat rice" is correct; "Rice I eat the" breaks the grammar. In programming, these grammar rules are called **syntax**.

```python
print("Namaste")      # ✅ correct syntax
print("Namaste"       # ❌ missing closing bracket  → SyntaxError
Print("Namaste")      # ❌ Python is case-sensitive: Print ≠ print → NameError
```

A human reading `print("Namaste"` would understand what you meant. **The computer will not.** It stops and reports an error. This feels strict at first, but it's actually helpful: the error message tells you *where* the problem is.

### Two kinds of mistakes

| | Syntax error | Logic error |
|---|---|---|
| What it is | You broke the language's grammar | The grammar is fine, but your *instructions* are wrong |
| Example | `print("Hi"` | You wanted the average but wrote `(a + b) * 2` instead of `(a + b) / 2` |
| Does the program run? | **No** — Python refuses and shows an error | **Yes** — but gives the wrong answer |
| Who finds it? | Python finds it for you | **You** have to find it, by testing |

Logic errors are harder to find, because the computer can't know what you *meant*. It only does what you *said*.

---

## 1.3.5 Who understands the code? Compilers and interpreters

The program that translates high-level code into something the machine can run comes in two main styles:

### 💡 Analogy — Translating a book vs. a live interpreter

| | **Compiler** | **Interpreter** |
|---|---|---|
| Like… | A translator who translates a **whole book** from Japanese to Nepali, prints it, and hands it to you. You can read it any time without the translator. | A **live interpreter** at a meeting, translating sentence by sentence as the speaker talks. |
| How it works | Translates the whole program into machine code **first**, creating a separate executable file (e.g. `.exe`) | Reads the program and runs it **line by line, as it goes** |
| Errors | Reports errors before the program runs at all | Runs until it hits the line with the error, then stops |
| Speed of the program | Usually faster | Usually slower |
| Examples | C, C++, Go, Rust | **Python**, JavaScript, Ruby |

### What Python actually does

When you run `python hello.py`, the **Python interpreter** (the program you will install in Chapter 2) does this:

```mermaid
flowchart LR
    A["hello.py<br/>(your source code)"] --> B["Python checks syntax<br/>and compiles to<br/><b>bytecode</b>"]
    B --> C["<b>Python Virtual Machine</b><br/>runs the bytecode<br/>step by step"]
    C --> D["CPU executes<br/>machine instructions"]
```

1. It checks your code for **syntax errors**. If there are any, it stops immediately and tells you.
2. It converts your code into a simpler in-between form called **bytecode**.
3. The **Python Virtual Machine (PVM)** — part of the interpreter — runs the bytecode one instruction at a time, using the CPU.

You don't need to remember the details. **The important point:** *the Python interpreter is the program that understands and runs your Python code.* Without it installed, a `.py` file is just a text file — your computer won't know what to do with it. That's why installing Python is our first step in Chapter 2.

### ⚠️ Common Pitfalls
- **"I wrote the code but nothing happened."** Writing and saving code does not run it. You must *run* it — with the ▶ button in VS Code, or `python hello.py` in the terminal.
- **Expecting the computer to guess.** `Print`, `print` and `PRINT` are three different words to Python. Spelling, brackets, quotes and capital letters all matter.
- **Panicking at red error messages.** An error is the interpreter *helping* you. Read the last line first — it says what kind of error, and the line number tells you where.

### ✅ Self-Check
1. What is the difference between an algorithm and a program?
2. Is Python a compiled or an interpreted language? What is the name of the program that runs Python code?
3. Your program to calculate the area of a rectangle runs without any error, but always prints the wrong answer. Is this a syntax error or a logic error?
4. Why can't you run a `.py` file on a computer that doesn't have Python installed?

<details>
<summary><b>Answer</b></summary>

1. An **algorithm** is the plan — the steps to solve a problem, which could be written in plain English. A **program** is that plan written in a programming language that a computer can run.
2. **Interpreted** (it compiles to bytecode internally, but you don't see a separate executable). It is run by the **Python interpreter**.
3. A **logic error** — the syntax is correct (it runs), but the instructions are wrong.
4. Because a `.py` file is only text. The CPU can't run it directly; it needs the **Python interpreter** to read and translate it.

</details>

---

**Next:** [1.4 — Why Programming? Why Python? →](./04-why-programming-and-python.md)
