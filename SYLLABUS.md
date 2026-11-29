# Python 101 — Course Syllabus

**Course:** Introduction to Python Programming
**Institution:** Southwestern College, Kathmandu
**Level:** First semester — no prior programming experience required
**Format:** 17 classes · 1.5 hours each · in-person, hands-on (bring your laptop to every class)

> A one-page PDF version is in [`Python_101_Syllabus.pdf`](./Python_101_Syllabus.pdf).

---

## 1. About this course

This course teaches you to **think like a programmer** and to **write real programs in Python**. We assume nothing: we begin with how a computer stores and processes information, install the tools together, learn to save and share our work with Git and GitHub, and then build up — one concept at a time — to writing your own programs with functions, files and objects.

In the final part of the course we take a short tour of what Python is used for in the real world — **Artificial Intelligence, Machine Learning and Web Development** — and finish with a **career roadmap** so you know what to learn next.

## 2. What you will be able to do by the end

1. Explain, in simple words, how a computer stores data and runs a program.
2. Set up a professional development environment (Python, VS Code, Git) on your own laptop.
3. Save the history of your code with Git and share it on GitHub.
4. Write, run and debug Python programs that take input, make decisions and repeat work.
5. Organize data using lists, tuples, dictionaries and sets.
6. Break a big problem into small, reusable functions.
7. Read from and write to files, and handle errors without your program crashing.
8. Model real-world things using classes and objects (Object-Oriented Programming).
9. Describe how Python is used in AI/ML and web development, and plan your own next steps.

## 3. How the course is organized

The course is divided into **chapters by topic, not by date.** Some chapters fit in one class; bigger ones take two or three. We move to the next chapter when the class understands the current one — **your questions are part of the plan, not a delay.**

Topics marked **(Stretch)** are covered if time allows; if we skip them in class, they will still be in the notes for you to read.

---

## 4. Chapters

### Part A — Foundations

#### Chapter 1 — How Computers & Programs Work
- What a computer is: input → processing → output, and storage
- Hardware basics: CPU, memory (RAM), storage
- Why computers use only 0 and 1: bits and bytes
- Number systems: decimal, binary and hexadecimal (and converting between them)
- How text, images and sound are stored as numbers
- How computers communicate — inside the machine and over a network
- What a program is; how it is written, stored and executed
- Programming languages, syntax, and the translator: compilers vs interpreters
- Why learn programming, why Python, and career scope

#### Chapter 2 — Setting Up Your Tools
- Installing **Python** on Windows, macOS and Linux
- Installing **VS Code** and the Python extension
- Installing and configuring **Git**
- The terminal: what it is and a few basic commands
- Writing and running your first program — two ways (VS Code ▶ button and the terminal)

#### Chapter 3 — Git & GitHub
- What version control is, and why every developer uses it
- Git vs GitHub
- Your first repository: `init`, `status`, `add`, `commit`, `log`
- Putting your code on GitHub: `remote`, `push`
- Getting code from GitHub: `clone`, `pull`
- (Stretch) `.gitignore` and good commit messages

### Part B — Python Fundamentals

#### Chapter 4 — First Steps: Values, Variables & Input/Output
- `print()` and comments
- Values and data types: `int`, `float`, `str`, `bool`
- Variables and naming rules
- Getting input from the user with `input()`
- Type conversion: `int()`, `float()`, `str()`
- Your first errors: reading an error message calmly

#### Chapter 5 — Operators & Making Decisions
- Arithmetic operators (`+ - * / // % **`) and operator precedence
- Comparison operators (`== != < > <= >=`) and Boolean values
- Logical operators: `and`, `or`, `not`
- `if`, `elif`, `else` — and why indentation matters in Python
- Nested decisions
- (Stretch) `match` statement

#### Chapter 6 — Loops: Repeating Work
- `while` loops and loop conditions
- `for` loops and `range()`
- `break` and `continue`
- Common loop patterns: counting, totals, searching, input validation
- Nested loops (printing patterns and tables)

#### Chapter 7 — Working with Text (Strings)
- Indexing and slicing
- Useful string methods (`upper`, `lower`, `strip`, `split`, `replace`, `find` …)
- f-strings for formatting output
- Strings are immutable — what that means
- Looping over text

### Part C — Organizing Data and Code

#### Chapter 8 — Lists & Tuples
- Creating, reading and changing lists
- Adding/removing items; sorting; `len`, `min`, `max`, `sum`
- Looping over lists
- Tuples and when to use them
- (Stretch) List comprehensions

#### Chapter 9 — Dictionaries & Sets
- Key–value pairs: creating, reading, updating, deleting
- Looping through dictionaries
- Nesting: lists of dictionaries (modelling real records)
- Sets and set operations (union, intersection, difference)
- Choosing the right collection for the job

#### Chapter 10 — Functions
- Why functions: don't repeat yourself
- Defining and calling functions; parameters and arguments
- `return` values vs printing
- Default and keyword arguments
- Variable scope: local vs global
- (Stretch) `*args`, `**kwargs`, `lambda`

#### Chapter 11 — Modules, Packages & Virtual Environments
- Importing modules; useful standard library modules (`math`, `random`, `datetime`)
- Splitting your own code across files
- Installing packages with `pip`
- Virtual environments (`venv`) — why every project gets its own

#### Chapter 12 — Errors, Exceptions & Files
- Types of errors: syntax errors, runtime errors, logic errors
- Handling errors with `try` / `except` / `else` / `finally`
- Debugging techniques (print debugging, VS Code debugger)
- Reading and writing text files with `with open(...)`
- (Stretch) Working with CSV and JSON files

### Part D — Object-Oriented Programming (OOP)

#### Chapter 13 — Classes & Objects
- Why OOP: modelling real-world things
- Classes vs objects
- The `__init__` method and `self`
- Attributes and methods
- Printing objects nicely with `__str__`

#### Chapter 14 — The Pillars of OOP
- Encapsulation: protecting an object's data
- Inheritance: building on existing classes; `super()`
- Polymorphism: same method name, different behaviour
- Abstraction: hiding the details
- Mini-project: a small system built with classes (e.g. library, bank account or inventory)

### Part E — Python in the Real World

#### Chapter 15 — A Taste of Data Science, Machine Learning & AI
- What AI, Machine Learning and Data Science actually mean
- How a machine "learns" from data — the idea, without heavy maths
- A first look at popular libraries: NumPy, pandas, scikit-learn
- Hands-on: train a tiny model and make a prediction
- How AI tools and large language models are used from Python

#### Chapter 16 — A Taste of Web Development
- How the web works: browser, server, HTTP request and response
- Frontend vs backend — where Python fits
- Python web frameworks: Flask, Django, FastAPI
- Hands-on: build and run a tiny web app / API on your laptop

#### Chapter 17 — Career Roadmap
- Career paths with Python: software/web developer, data analyst, data scientist, ML/AI engineer, automation/DevOps, QA
- What to learn next for each path
- Building a portfolio: GitHub, projects, internships
- How to keep learning on your own: practice sites, documentation, communities

---

## 5. How you will learn

- **Live coding:** most of each class is spent writing code together. Type along — don't just watch.
- **Notes in this repository:** every chapter has written notes and runnable example programs. Read them after class.
- **Self-Check questions:** at the end of each section. Try them honestly before looking at the answer.
- **Practice exercises:** given at the end of chapters, to do between classes — and saved to your own GitHub from Chapter 3 onwards.
- **Questions are welcome:** ask in class at any time. If something is unclear to you, it is probably unclear to others too.

## 6. What you need

- A **laptop** (Windows, macOS or Linux) that you bring to every class, with permission to install software on it.
- About **1.5 GB of free disk space** and an internet connection for the first setup.
- A free **GitHub account** (we create it in Chapter 3).
- No textbook is required. Optional free resources:
  - Official Python tutorial — <https://docs.python.org/3/tutorial/>
  - *Automate the Boring Stuff with Python* (free online) — <https://automatetheboringstuff.com/>
  - W3Schools Python — <https://www.w3schools.com/python/>

## 7. Tips for succeeding

1. **Type every example yourself.** Copy-pasting teaches your clipboard, not you.
2. **Errors are normal.** Professional programmers see error messages all day. Read them — they usually tell you what's wrong and on which line.
3. **Practice a little every day.** 20 minutes daily beats 3 hours the night before.
4. **Don't fall behind silently.** Each chapter builds on the previous one — ask early.
