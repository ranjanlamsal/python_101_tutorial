# 2.2 — Installing VS Code

**Visual Studio Code (VS Code)** is a free **code editor** from Microsoft. It's where you'll write your programs. It colours your code so it's easier to read, underlines mistakes, and has a built-in terminal and a ▶ Run button.

> **Editor vs interpreter:** VS Code is where you *write* code. Python (installed in 2.1) is what *runs* it. You need both.

> ⚠️ **Visual Studio Code** is not the same as **Visual Studio** (a different, much larger program). Download the one with **"Code"** in the name.

Download page for all systems: **<https://code.visualstudio.com/download>**

---

## Windows

1. On the download page, click the big **Windows** button (the **User Installer**, x64).
2. Run the downloaded `VSCodeUserSetup-....exe`.
3. Accept the agreement → **Next**.
4. On the **"Select Additional Tasks"** screen, tick:
   - ✅ **Add "Open with Code" action to Windows Explorer file context menu**
   - ✅ **Add "Open with Code" action to Windows Explorer directory context menu**
   - ✅ **Add to PATH** (usually already ticked — keep it)
5. **Next → Install → Finish.**

## macOS

1. On the download page, click the **Mac** button. You get a `.zip` file (Universal — works on Intel and Apple Silicon).
2. Double-click the `.zip` to extract **Visual Studio Code.app**.
3. **Drag Visual Studio Code.app into your Applications folder.** (Don't run it from Downloads.)
4. Open VS Code from Applications (or Cmd + Space → "Visual Studio Code").
5. Let the terminal use the `code` command:
   - Press **Cmd + Shift + P** to open the **Command Palette**.
   - Type `shell command` and choose **Shell Command: Install 'code' command in PATH**.

## Linux

**Ubuntu / Debian:** download the **`.deb`** file, then in the terminal (in your Downloads folder):

```bash
cd ~/Downloads
sudo apt install ./code_*.deb
```

**Fedora:** download the **`.rpm`** file, then:

```bash
cd ~/Downloads
sudo dnf install ./code-*.rpm
```

**Any distro with Snap:**

```bash
sudo snap install code --classic
```

---

## Install the Python extension (all systems)

Out of the box, VS Code doesn't know much about Python. The **Python extension** adds code colouring, error underlines, auto-complete and the ▶ Run button.

1. Open VS Code.
2. Click the **Extensions** icon in the left sidebar (it looks like **four small squares**), or press **Ctrl + Shift + X** (Windows/Linux) / **Cmd + Shift + X** (macOS).
3. Search for **`Python`**.
4. Choose the one by **Microsoft** (blue tick ✔️, millions of downloads) and click **Install**.
   It automatically installs its helpers too (Pylance, Python Debugger) — that's expected.

> ⚠️ Only install extensions published by **Microsoft** (or ones your instructor names). Random extensions can slow down VS Code or cause confusing behaviour.

---

## A quick tour of VS Code

```
┌──────────────────────────────────────────────────────────────┐
│  File  Edit  Selection  View  Go  Run  Terminal  Help        │
├────┬──────────────┬──────────────────────────────────────────┤
│ 📄 │  EXPLORER     │  hello.py                         ▶      │
│ 🔍 │  ▾ python101  │  1  print("Hello, World!")              │
│ ⑂  │     hello.py  │  2                                       │
│ ▷  │               │          ← EDITOR (you write code here)  │
│ ⊞  │               ├──────────────────────────────────────────┤
│    │               │  TERMINAL                                │
│    │               │  > python hello.py                        │
│    │               │  Hello, World!   ← (results appear here)  │
└────┴──────────────┴──────────────────────────────────────────┘
 Activity bar   Side bar        Editor (top) and Terminal (bottom)
```

| Part | What it's for |
|---|---|
| **Activity bar** (far left icons) | Explorer (files), Search, Source Control (Git), Run & Debug, Extensions |
| **Explorer** | The files in the folder you opened |
| **Editor** | Where you write code. Each file opens in a tab |
| **Terminal** | A terminal *inside* VS Code. Open it from **Terminal → New Terminal**, or **Ctrl + `** (the key above Tab) |
| **▶ button** (top right) | Runs the current Python file |

### Useful settings for beginners
- **Auto Save:** **File → Auto Save** (tick it). Unsaved files are a top cause of "I changed the code but nothing changed!"
- **Bigger text:** **Ctrl + =** / **Cmd + =** to zoom in, **Ctrl + -** / **Cmd + -** to zoom out.

### ⚠️ Common Pitfalls
- **Installed "Visual Studio" instead of "Visual Studio Code".** Uninstall it; install VS Code.
- **A white dot on the file's tab** means the file is **not saved**. Press **Ctrl + S** / **Cmd + S** (or turn on Auto Save).
- **Opening a single file instead of a folder.** Always use **File → Open Folder…** for your course folder, so VS Code shows all your files and runs them from the right place.

---

**Next:** [2.3 — Installing Git →](./03-install-git.md)
