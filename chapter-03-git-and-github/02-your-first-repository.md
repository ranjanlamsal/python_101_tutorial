# 3.2 — Your First Repository

> **Goal of this section:** turn your `python101` folder into a Git repository, understand the **three areas** (working directory → staging area → repository), and make your first commits — all on your own laptop, no internet needed.

---

## 3.2.1 Open your folder and terminal in VS Code

We do everything inside **VS Code's built-in terminal**, so we are always in the right folder.

1. Open VS Code → **File → Open Folder…** → choose your **`python101`** folder (Windows/macOS: inside `Documents`; Linux: `~/python101`).
2. Open the terminal: **Terminal → New Terminal** (shortcut: **Ctrl + `** — the key above Tab).
3. Check where you are with **`pwd`**. The path must end in **`python101`** — e.g. `C:\Users\ram\Documents\python101` (Windows), `/Users/ram/Documents/python101` (macOS), `/home/ram/python101` (Linux).

---

## 3.2.2 `git init` — create the repository

### 🔴 LIVE DEMO — Turn `python101` into a repository

```bash
git init
```

```
Initialized empty Git repository in /Users/ram/Documents/python101/.git/
```

(On Windows the path looks like `C:/Users/ram/Documents/python101/.git/`.)

What to observe:
- Git created the hidden **`.git`** folder (Section 3.1.4). Your files did not change at all.
- "Empty" means **no commits yet** — Git is watching the folder, but has saved nothing.
- You run `git init` **only once per project**. If you run it again, Git just says `Reinitialized existing Git repository` — no harm done.

Want to see the hidden folder? Run `ls -a` (macOS/Linux) or `ls -Force` (Windows PowerShell). VS Code hides `.git` in its Explorer on purpose.

> ⚠️ **Never run `git init` in your home folder, your Desktop, or `Documents` itself.** Git would then try to track *every* file inside — thousands of photos, downloads and documents. Always check with `pwd` first: you must be **inside `python101`**. If it happens by mistake, stop and ask the instructor.

---

## 3.2.3 `git status` — "Git, what's going on?"

`git status` is the command you will type most often. It tells you what Git sees right now. It never changes anything, so run it whenever you're unsure.

```bash
git status
```

```
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	check_setup.py
	hello.py

nothing added to commit but untracked files present (use "git add" to track)
```

What to observe:
- **`On branch main`** — `main` is the name of your line of history. You set this name in Chapter 2 with `init.defaultBranch main`.
- **Untracked files** — files that Git can see, but has **never saved**. Git doesn't track a file until you tell it to.
- Git even tells you the next step: `use "git add"`.

---

## 3.2.4 The three areas — the most important idea in this chapter

Git doesn't save files straight into history. There is a step in the middle. Every change moves through **three areas**:

1. **Working directory** — your project folder: the files you see, edit and save in VS Code.
2. **Staging area** — a "waiting list" of changes that will go into the **next** commit. `git add` puts changes here.
3. **Repository** — the history of all commits, stored in `.git`. `git commit` moves the staged changes here.

```mermaid
flowchart LR
    A["📁 <b>Working directory</b><br/>your files<br/>(edit & save)"] -- "git add" --> B["📦 <b>Staging area</b><br/>changes ready for<br/>the next commit"]
    B -- "git commit -m '...'" --> C["🗄️ <b>Repository</b><br/>history of commits<br/>(inside .git)"]
```

### 💡 Analogy — Sending a parcel

Imagine you're sending a parcel to your family in Pokhara.

1. **Your room** = the **working directory**. Things are everywhere — some ready to send, some not.
2. **The open box** = the **staging area**. You choose what goes in: `git add` = **put an item in the box**. You can add one thing at a time, and you don't have to add everything in the room.
3. **Sealing and labelling the box** = `git commit`. Once it's sealed, with a label saying what's inside (the commit message), it goes on the shelf of sent parcels = the **repository**.

**Why the middle step?** It lets you choose exactly what goes into each commit. For example, if you changed three files but only one is finished, you can commit just that one.

---

## 3.2.5 `git add` and `git commit` — your first commit

### 🔴 LIVE DEMO — Stage and commit `hello.py`

**Step 1 — Put `hello.py` in the box (stage it):**

```bash
git add hello.py
git status
```

`git status` now lists `hello.py` under **Changes to be committed** (in green) — it is in the staging area. `check_setup.py` is still under **Untracked files**.

**Step 2 — Seal the box (commit):**

```bash
git commit -m "Add hello program"
```

```
[main (root-commit) a1b2c3d] Add hello program
 1 file changed, 3 insertions(+)
 create mode 100644 hello.py
```

What to observe:
- **`-m`** means "**message**". The text in quotes is your commit message.
- **`root-commit`** means this is the very first commit in the repository.
- **`a1b2c3d`** is the commit's short **ID**. Yours will be different — every commit gets its own.
- Only `hello.py` went in, because only `hello.py` was in the box. `check_setup.py` is still untracked.

**Step 3 — Stage everything else, and commit:**

```bash
git add .
git commit -m "Add setup checker"
git status
```

The **dot** (`.`) means "**everything in this folder** that has changed". Notice the **space** between `add` and `.`. The last command prints:

```
On branch main
nothing to commit, working tree clean
```

**"Working tree clean"** means: everything in your folder is safely saved in a commit. 🎉

---

## 3.2.6 `git log --oneline` — see your history

```bash
git log --oneline
```

```
b7c8d9e (HEAD -> main) Add setup checker
a1b2c3d Add hello program
```

One line per commit, newest at the top. `HEAD -> main` means "you are here".

> If you ever see a `:` or `(END)` at the bottom of the terminal and can't type, Git is showing a long list page by page. Press **`q`** to quit.

---

## 3.2.7 Change a file → see the difference → commit again

### 🔴 LIVE DEMO — The edit cycle

1. Open `hello.py` and add one line at the end, then **save** (Ctrl/Cmd + S):

```python
print("Namaste! This is my first Git project.")
```

2. Ask Git what changed:

```bash
git status
```

```
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   hello.py

no changes added to commit (use "git add" and/or "git commit -a")
```

Git noticed: `hello.py` is **modified** (changed since the last commit), but not staged yet.

3. See **exactly** what changed:

```bash
git diff
```

```diff
diff --git a/hello.py b/hello.py
index 3b18e51..9c2f4d7 100644
--- a/hello.py
+++ b/hello.py
@@ -1,3 +1,4 @@
 print("Hello, World!")
 print("My name is Ram Sharma")
 print("I am learning Python at Southwestern College")
+print("Namaste! This is my first Git project.")
```

Lines starting with **`+`** were added (shown in green). Lines starting with **`-`** were removed (shown in red). Press **`q`** if the terminal waits.

4. Stage and commit:

```bash
git add hello.py
git commit -m "Add greeting message"
git log --oneline
```

```
e4f5a6b (HEAD -> main) Add greeting message
b7c8d9e Add setup checker
a1b2c3d Add hello program
```

Three save points. **This is the cycle you will repeat for the rest of the course:** edit → save → `git add` → `git commit`.

---

## 3.2.8 Writing good commit messages

A commit message is a note to **your future self** (and your teammates). In two months, "stuff" will mean nothing.

| ✅ Good | ❌ Bad |
|---|---|
| `Add greeting message` | `stuff` |
| `Fix spelling in welcome text` | `asdf` |
| `Add program to calculate area` | `changes` |
| `Ask user for their name` | `final version!!!` |

Simple rules: keep it **short** (one line, about 50 characters), say **what changed**, and start with a verb like a command — **Add**, **Fix**, **Change**, **Remove**.

---

## 3.2.9 `.gitignore` — files Git should never track

Some files should **never** go into a repository. They are created automatically by Python or your operating system, and they are not your work. You list them in a special file called **`.gitignore`**.

1. In VS Code, create a new file in `python101` named exactly **`.gitignore`** (it starts with a dot and has no other extension).
2. Type:

```gitignore
# Files Git should ignore
__pycache__/
.venv/
.DS_Store
```

| Line | What it is |
|---|---|
| `__pycache__/` | A folder Python creates automatically to make programs start faster |
| `.venv/` | A "virtual environment" folder — we learn about these later in the course |
| `.DS_Store` | A hidden file macOS creates in folders (harmless on Windows/Linux to list it) |

3. Save, then commit it:

```bash
git add .gitignore
git commit -m "Add gitignore"
```

Git now ignores anything matching these names. Lines starting with `#` are comments for humans.

---

## 3.2.10 The same thing in VS Code's Source Control panel

VS Code has a **Source Control** panel (the branch-like icon on the left side bar, or **Ctrl + Shift + G** / **Cmd + Shift + G**). It shows the same information as `git status`:

| You see | Meaning | Same as |
|---|---|---|
| **U** next to a file | **Untracked** — Git has never saved it | "Untracked files" in `git status` |
| **M** next to a file | **Modified** since the last commit | "modified:" in `git status` |
| **+** button on a file | Stage this file | `git add <file>` |
| Message box + **✓ Commit** | Commit the staged files | `git commit -m "..."` |

The panel is a nice **helper**, but in this course we learn the **commands**. They work everywhere — on any laptop, any server, any editor — and they help you understand what the buttons actually do.

---

## 🔴 Activity — `about_me.txt` in three commits (~10 min)

In your `python101` folder:

1. Create `about_me.txt` with one line: your **name**. Save. Then `git add about_me.txt` and `git commit -m "Add my name"`.
2. Add a second line: your **favourite food**. Save, add, commit with a good message.
3. Add a third line: your **dream job**. Save, add, commit.
4. Run `git log --oneline`. You should see **3 new commits** on top of the earlier ones.

Bonus: before each `git add`, run `git status` and `git diff` and read what they say.

### ⚠️ Common Pitfalls
- **`fatal: not a git repository (or any of the parent directories): .git`** → you're in the wrong folder, or you never ran `git init`. Check with `pwd`, then `cd` into `python101`.
- **`Author identity unknown` / `Please tell me who you are`** → you skipped the one-time setup. Run the `git config --global user.name …` and `user.email …` commands from [Chapter 2.3](../chapter-02-setting-up-tools/03-install-git.md), then commit again.
- **Forgot to save the file** → `git status` says `nothing to commit`. Press Ctrl/Cmd + S first.
- **Forgot `-m`** → Git opens a text editor for the message. If it's VS Code, type the message on the first line, save and close the tab. If it's a strange black screen (the Vim editor), press **Esc**, type **`:q!`**, press **Enter**, and run the command again *with* `-m "..."`.
- **`gitadd .`** or **`git add.`** → you need spaces: `git add .`
- **Windows:** a warning like `LF will be replaced by CRLF` → this is harmless. Windows and Mac/Linux end lines differently; Git handles it for you.

### ✅ Self-Check
1. What does `git init` create, and how many times do you run it per project?
2. Name the three areas, in order.
3. In the parcel analogy, which command puts an item in the box, and which seals it?
4. `git status` shows `modified: hello.py` under "Changes not staged for commit". What two commands do you run to save this change in history?
5. Which is the better commit message: `update` or `Fix wrong total in shopping bill`? Why?
6. Why do we put `__pycache__/` in `.gitignore`?

<details>
<summary><b>Answer</b></summary>

1. It creates the hidden **`.git`** folder, which turns the folder into a repository. You run it **once** per project.
2. **Working directory → staging area → repository.**
3. `git add` puts it in the box (staging). `git commit` seals and labels it (saves it in the repository).
4. `git add hello.py` then `git commit -m "your message"`.
5. `Fix wrong total in shopping bill` — it says exactly what changed. `update` tells you nothing.
6. Python creates it automatically; it isn't code you wrote, so it doesn't belong in the history.

</details>

### 🚀 Going Further
- `git log` (without `--oneline`) shows each commit's author, email, date and message. `git show a1b2c3d` shows what changed in one commit (use an ID from your own log).
- `git diff --staged` shows changes that are staged but not yet committed.
- `git restore hello.py` throws away your **uncommitted** changes to that file and brings back the last committed version. Careful — those changes are gone for good.

---

**Next:** [3.3 — GitHub: Push and Clone →](./03-github-push-and-clone.md)
