# 2.1 — Installing Python

> **Remember from Chapter 1:** a `.py` file is just text. The **Python interpreter** is the program that reads and runs it. This step installs the interpreter.

> **Any Python version 3.12 or newer is fine for this course.** At the time of writing, the latest is **3.15.x**. Don't install Python 2 — it's obsolete.

Jump to your operating system:
- [Windows](#windows)
- [macOS](#macos)
- [Linux (Ubuntu / Debian / Fedora / Arch)](#linux)

---

## First: how to open a terminal

A **terminal** (also called command line, console or shell) is a window where you control the computer by **typing commands** instead of clicking. Programmers use it all the time. We need it now to check our installs.

| OS | How to open it |
|---|---|
| **Windows** | Press the **Windows key**, type `terminal` (or `powershell`), press **Enter** |
| **macOS** | Press **Cmd + Space**, type `terminal`, press **Enter** |
| **Linux** | Press **Ctrl + Alt + T** (Ubuntu), or find "Terminal" in your apps menu |

You type a command, press **Enter**, and the computer prints a reply. Try this harmless one:

```bash
echo Hello
```

It should print `Hello`. That's all a terminal is.

> ⚠️ **Important:** after installing any new software, **close the terminal and open a new one.** An already-open terminal does not know about newly installed programs.

---

## Windows

python.org now recommends the **Python install manager** for Windows. It installs Python and lets you update or switch versions later with simple commands.

### Step 1 — Download and install the Python install manager

Choose **one** of these (not both — they can't be installed together):

- **Option A — from python.org (recommended in class):**
  1. Go to **<https://www.python.org/downloads/>**
  2. Under *"Download the latest version for Windows"*, click **Download Python install manager**.
  3. Open the downloaded file and click **Install**.

- **Option B — from the Microsoft Store:**
  1. Open the **Microsoft Store**, search for **Python install manager** (published by the Python Software Foundation).
  2. Click **Install**.

### Step 2 — First run

1. Open a **new** terminal (Windows key → `terminal` → Enter).
2. Type:
   ```bash
   python
   ```
3. The first time, it may ask a few **yes/no questions** in the terminal — for example, whether to **add a folder to your PATH** and whether to **install the latest Python**. Answer **`y`** (yes) to both and press **Enter**. If it starts downloading Python, wait until it finishes.
4. If you now see a `>>>` prompt, Python is running. Type `exit()` and press **Enter** to leave.

> **What is PATH?** It's the list of folders Windows searches when you type a command. If Python's folder isn't on the PATH, typing `python` gives *"'python' is not recognized…"*. Saying **yes** to the PATH question avoids this.

### Step 3 — Verify

Close the terminal, open a **new** one, and type:

```bash
python --version
```

✅ You should see something like `Python 3.15.2`.

You can also use the **`py`** command — it does the same thing:

```bash
py --version
```

### Alternative — the classic installer (if the install manager gives you trouble)

python.org still offers the older "standalone installer" (it is being phased out, but works fine for this course):

1. On **<https://www.python.org/downloads/>**, click **"get the standalone installer"** (64-bit) for Windows.
2. Run it. On the **first screen, tick the checkbox at the bottom: "Add python.exe to PATH".** ← *the most common mistake is missing this.*
3. Click **Install Now**, wait, then click **Close**.
4. Verify with `python --version` in a **new** terminal.

### ⚠️ Windows pitfalls
- **Typing `python` opens the Microsoft Store.** Windows has a fake "python" shortcut. Fix: Start menu → search **"Manage app execution aliases"** → turn **off** the two entries named *App Installer python.exe / python3.exe*. (If you installed the install manager, keep the *Python (default)* alias **on**.) Then open a new terminal.
- **`'python' is not recognized as an internal or external command`** → Python is not on PATH. Try `py --version`. If that works, use `py` instead of `python`. Otherwise, re-run the first-run setup (`py install --configure`) or reinstall and say yes to PATH.
- **You installed both the Store and the python.org version** → uninstall one of them (Settings → Apps).

---

## macOS

macOS may already have an old Python from Apple. **Install the official one from python.org** anyway — it's newer and the one we'll use.

### Step 1 — Download and install

1. Go to **<https://www.python.org/downloads/>**
2. Click the **Download Python 3.15.x** button (it detects macOS automatically). You get a `.pkg` file.
3. Double-click the `.pkg` and follow the installer: **Continue → Continue → Agree → Install**. Enter your Mac login password when asked.

### Step 2 — Install certificates (don't skip!)

When the installer finishes, a Finder window opens at **Applications → Python 3.15**.
- Double-click **`Install Certificates.command`**. A Terminal window opens and runs.
- Wait until you see **`update complete`**, then close that window.

> Why? Without this step, Python programs that download things from the internet (which we'll do later) fail with an `SSL: CERTIFICATE_VERIFY_FAILED` error.

### Step 3 — Verify

Open a **new** Terminal and type:

```bash
python3 --version
```

✅ You should see `Python 3.15.2` (or similar).

> **On macOS, the command is `python3`, not `python`.** Use `python3` everywhere in this course where the notes say `python`. Same for `pip3` instead of `pip`.

### 🚀 Going Further — Homebrew
If you already use **Homebrew** (a package manager for Mac), you can instead run `brew install python`. Don't install Homebrew just for this — the python.org installer is enough.

### ⚠️ macOS pitfalls
- **`python3 --version` shows an old version like 3.9.6** → that's Apple's built-in Python. Close the terminal, open a new one, and check again. If it's still old, the python.org install didn't complete — run the `.pkg` again.
- **A popup asks to install "command line developer tools"** → that's fine; click **Install**. (We need these for Git anyway — see 2.3.)

---

## Linux

Most Linux distributions **already include Python 3**. Check first:

```bash
python3 --version
```

If you see `Python 3.12` or newer, you only need to add the extra tools below. If you see an older version (like 3.10), it's still fine for almost everything in this course.

### Ubuntu / Debian / Linux Mint

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### Fedora

```bash
sudo dnf install python3 python3-pip
```

### Arch / Manjaro

```bash
sudo pacman -S python python-pip
```

`sudo` asks for **your login password**. Nothing appears on the screen while you type it — that's normal. Type it and press **Enter**.

### Verify

```bash
python3 --version
```

> **On Linux, the command is `python3`**, just like on macOS. Do **not** try to remove or replace the system Python — your operating system depends on it.

---

## ✅ Self-Check

1. Why do you need to open a **new** terminal after installing Python?
2. On your own laptop, is the command `python` or `python3`?
3. What does the PATH do?

<details>
<summary><b>Answer</b></summary>

1. A terminal reads the list of available programs (the PATH) only when it starts. An old terminal doesn't know about the new install.
2. Windows: `python` (or `py`). macOS / Linux: `python3`.
3. PATH is the list of folders the system searches when you type a command name. Python's folder must be on it for the `python` command to work.

</details>

---

**Next:** [2.2 — Installing VS Code →](./02-install-vscode.md)
