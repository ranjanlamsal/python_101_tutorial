# Chapter 2 — Setting Up Your Tools

In this chapter you turn your laptop into a programmer's laptop. We install three tools — the same three that professional Python developers use every day:

| Tool | What it is | Analogy |
|---|---|---|
| **Python** | The **interpreter** that reads and runs your code | The cook who follows the recipe |
| **VS Code** | The **editor** where you write your code | The notebook where you write the recipe |
| **Git** | **Version control** — keeps the history of your code | A diary of every change you made to the recipe |

## Learning objectives

By the end of this chapter you should be able to:

1. Install Python, VS Code and Git on **your** operating system (Windows, macOS or Linux).
2. Open a terminal and run basic commands.
3. Check that each tool is installed, using `--version`.
4. Write, save and run a Python program — with the ▶ button **and** from the terminal.
5. Read a simple error message and fix it.

> **Installing on your own?** Use the illustrated step-by-step guide: [`installation_guide.pdf`](./installation_guide.pdf) (or the online version your instructor shared). It shows exactly what to click on Windows, macOS and Linux.

## Before you start

- You need **admin rights** on your laptop (permission to install software) and about **1.5 GB** of free disk space.
- If the internet is slow, ask the instructor — installers may be available on a USB drive.
- Keep your laptop **plugged in** during installation.

## Follow in this order

| # | Section | Time |
|---|---|---|
| 2.1 | [Installing Python](./01-install-python.md) (+ how to open a terminal) | ~10 min |
| 2.2 | [Installing VS Code](./02-install-vscode.md) (+ Python extension) | ~10 min |
| 2.3 | [Installing Git](./03-install-git.md) (+ one-time setup) | ~10 min |
| 2.4 | [Your First Program & Final Checks](./04-first-program-and-checks.md) | ~10 min |

## Code

| File | What it does |
|---|---|
| [`code/hello.py`](./code/hello.py) | Your first program |
| [`code/check_setup.py`](./code/check_setup.py) | Checks Python, Git and VS Code and tells you what's missing |

## The one-line summary for each OS

| | Windows | macOS | Linux (Ubuntu) |
|---|---|---|---|
| **Python** | Python install manager from python.org | `.pkg` from python.org + *Install Certificates* | `sudo apt install python3 python3-pip python3-venv` |
| **VS Code** | User Installer (tick *Add to PATH*) | `.zip` → drag to Applications | `.deb` or `sudo snap install code --classic` |
| **Git** | Git for Windows installer | `git --version` → install developer tools | `sudo apt install git` |
| **Run Python** | `python` | `python3` | `python3` |

## Done when…

Running `check_setup.py` shows **three `[OK]` lines** and your `hello.py` prints your name.
