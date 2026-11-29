# 2.4 — Your First Program & Final Checks

Everything is installed. Now let's prove it works by writing and running a real program — the same **write → store → execute** cycle from Chapter 1.

---

## Step 1 — Make a course folder

Make one folder for all your work in this course. Put it somewhere easy to find:

| OS | Suggested location |
|---|---|
| Windows | `Documents\python101` |
| macOS | `Documents/python101` |
| Linux | `~/python101` |

> ⚠️ Use a folder name **without spaces** (`python101`, not `python 101`). Spaces in folder names cause small headaches in the terminal later.

## Step 2 — Open the folder in VS Code

**File → Open Folder…** → choose `python101` → **Open**.
If VS Code asks *"Do you trust the authors of the files in this folder?"* → click **Yes, I trust the authors** (it's your own folder).

## Step 3 — Create `hello.py`

1. In the Explorer side bar, click the **New File** icon (📄+) next to the folder name.
2. Name it exactly **`hello.py`** — the **`.py`** ending tells VS Code and Python that it's a Python file.
3. Type this (don't copy-paste — type it):

```python
print("Hello, World!")
print("My name is Your Name")
print("I am learning Python at Southwestern College")
```

4. Save: **Ctrl + S** (Windows/Linux) / **Cmd + S** (macOS).

### 🔴 LIVE DEMO — Run it, way 1: the ▶ button
Click the **▶ (Run Python File)** button at the top right of the editor. A terminal opens at the bottom and you'll see your three lines printed.

> If VS Code asks you to **select a Python interpreter**, choose the one that shows the version you installed (e.g. *Python 3.15.2*). You can change it any time: **Ctrl + Shift + P** / **Cmd + Shift + P** → type **Python: Select Interpreter**.

### 🔴 LIVE DEMO — Run it, way 2: the terminal
Open the terminal inside VS Code: **Terminal → New Terminal**. Then type:

```bash
# Windows
python hello.py

# macOS / Linux
python3 hello.py
```

Same output. **This is what the ▶ button does for you behind the scenes** — it just types this command.

### Now break it on purpose
Delete the closing `)` from the first line, save, and run again. You'll see something like:

```
  File "hello.py", line 1
    print("Hello, World!"
         ^
SyntaxError: '(' was never closed
```

This is the **interpreter** from Chapter 1 refusing to run code with a **syntax error**. Notice it tells you **the file, the line number, and the problem.** Put the `)` back and run again. 🎉

---

## Step 4 — The setup checker

Copy the file [`code/check_setup.py`](./code/check_setup.py) into your `python101` folder (or create it and type/paste the contents), then run it:

```bash
# Windows
python check_setup.py

# macOS / Linux
python3 check_setup.py
```

It checks your Python version, Git and VS Code, and tells you exactly what's missing. **Everyone should see three `OK` lines before leaving the setup class.**

---

## Final checklist

| # | Check | Command (in a **new** terminal) | Expected |
|---|---|---|---|
| 1 | Python installed | `python --version` (Win) / `python3 --version` (Mac/Linux) | `Python 3.12` or newer |
| 2 | Git installed | `git --version` | `git version 2.x.x` |
| 3 | Git knows who you are | `git config --global user.name` | your name |
| 4 | VS Code from terminal | `code --version` | a version number |
| 5 | Python extension | VS Code → Extensions → "Python" by Microsoft | Installed |
| 6 | First program runs | `python hello.py` / `python3 hello.py` | your 3 lines printed |

---

## A few terminal commands worth knowing

You'll use the terminal throughout the course. These are enough for now:

| What you want | Windows (PowerShell) | macOS / Linux |
|---|---|---|
| Where am I? | `pwd` | `pwd` |
| What files are here? | `ls` (or `dir`) | `ls` |
| Go into a folder | `cd python101` | `cd python101` |
| Go up one folder | `cd ..` | `cd ..` |
| Clear the screen | `cls` (or `clear`) | `clear` |
| Run a Python file | `python file.py` | `python3 file.py` |
| Stop a running program | **Ctrl + C** | **Ctrl + C** |

> 💡 Press **Tab** to auto-complete file and folder names, and the **↑ arrow** to bring back your previous command. These two keys save programmers hours.

---

## Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `'python' is not recognized…` (Windows) | Python not on PATH | Try `py --version`. Otherwise see the Windows pitfalls in [2.1](./01-install-python.md#windows) |
| Typing `python` opens the Microsoft Store | Windows app alias | Start → "Manage app execution aliases" → turn off *App Installer* python entries |
| `command not found: python` (Mac/Linux) | The command is `python3` | Use `python3` |
| `can't open file 'hello.py': No such file or directory` | Terminal is in a different folder | `cd` into your `python101` folder, or open the folder in VS Code and use its terminal |
| Code changed but output didn't | File not saved | Ctrl/Cmd + S, or turn on **File → Auto Save** |
| ▶ button missing in VS Code | Python extension not installed, or file isn't `.py` | Install the Python extension; check the file name ends in `.py` |
| `code: command not found` (Mac) | Shell command not installed | VS Code → Cmd + Shift + P → **Shell Command: Install 'code' command in PATH** |
| Something still doesn't work | — | Restart VS Code. Then restart the laptop. Then ask! |

### ✅ Self-Check
1. What's the difference between what VS Code does and what Python does?
2. What does the ▶ button actually do?
3. You ran `python hello.py` and got `No such file or directory`. What's the first thing to check?

<details>
<summary><b>Answer</b></summary>

1. VS Code is the **editor** — where you write and save the code. Python is the **interpreter** — it reads and runs the code.
2. It runs the command `python hello.py` (or `python3 …`) for you in the terminal.
3. Whether the terminal is **in the same folder** as `hello.py` — check with `pwd` and `ls`.

</details>

---

🎉 **Done!** Your laptop is now a programmer's laptop. In [Chapter 3](../chapter-03-git-and-github/README.md) we save this folder's history with Git and put it on GitHub. Real Python starts in Chapter 4.
