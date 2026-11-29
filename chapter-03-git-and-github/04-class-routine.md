# 3.4 — Your Class Routine: Fork, Branch, Merge

> **Goal of this section:** get your own copy of the course repository, and know exactly what to type at the start and end of every class, so you always have the newest content and your own work is always saved on GitHub.

**The course repository:** <https://github.com/ranjanlamsal/python_101_tutorial>

Before every class, your instructor pushes the new chapter to this repository: its **notes**, **code** and **presentation slides**. You keep your **own copy** of it on GitHub, pull in the new chapter each class, and add your own work on top.

---

## 3.4.1 Three new ideas: fork, upstream, branch

| Word | Meaning |
|---|---|
| **Fork** | Your own copy of someone else's repository, **on GitHub**, under your account. You can change your fork freely; the original is not affected. |
| **`origin`** | Your fork on GitHub (`github.com/YOUR-USERNAME/python_101_tutorial`). You **push** here. |
| **`upstream`** | The instructor's original repository (`github.com/ranjanlamsal/python_101_tutorial`). You **pull** new content from here. |
| **Branch** | A separate line of commits inside a repository. Work on one branch does not touch the others until you **merge**. |
| **Merge** | Bring the commits of one branch into another, e.g. your day branch into your `main`. |

### 💡 Analogy — The class textbook

The instructor's repository is the **class textbook**. Your **fork** is your own copy of the book. Each class you start a fresh **notebook section** (your day branch) and write all over it. At the end of the day you **staple** that section into your copy of the book (merge into your `main`). Next class, you add the teacher's new chapter to your copy (pull from `upstream`) and start a new section.

```mermaid
flowchart LR
    U["🌐 upstream<br/>ranjanlamsal/python_101_tutorial<br/>(instructor)"] -- "Fork (once, on GitHub)" --> O["🌐 origin<br/>YOU/python_101_tutorial<br/>(your fork)"]
    O -- "git clone (once)" --> L["💻 Your laptop"]
    U -- "git pull upstream main<br/>(every class)" --> L
    L -- "git push origin …<br/>(every class)" --> O
```

### Branch names

Use **`day<N>_<yourname>`**: the class number, an underscore, then your first name, in **lowercase**, with **no spaces**. For example `day3_ranjan` or `day4_sita`. Anyone looking at your fork (including your instructor) can see which day it is and whose work it is.

---

## 3.4.2 First time only — fork, clone, connect upstream

### Step 1 — Fork on GitHub

1. Sign in to GitHub and open <https://github.com/ranjanlamsal/python_101_tutorial>.
2. Click **Fork** (top-right), then **Create fork**.
3. You are now on **your** copy: the address shows `github.com/YOUR-USERNAME/python_101_tutorial`.

### Step 2 — Clone your fork

Open a terminal in your **Documents** folder (not inside `python101` or any other repository) and clone **your fork**, not the instructor's repository:

```bash
cd Documents
git clone https://github.com/YOUR-USERNAME/python_101_tutorial.git
cd python_101_tutorial
code .
```

Replace `YOUR-USERNAME` with your GitHub username (or copy the address from the green **Code** button on your fork). `code .` opens the folder in VS Code. From now on, use **VS Code's terminal** (**Terminal → New Terminal**) for all the Git commands below.

> On Linux your Documents folder may not exist. Then clone into your home folder: skip the `cd Documents` line.

### Step 3 — Connect the instructor's repository as `upstream`

```bash
git remote add upstream https://github.com/ranjanlamsal/python_101_tutorial.git
git remote -v
```

`git remote -v` should now list **two** remotes: `origin` (your fork) and `upstream` (the instructor's repository).

You do these three steps **once**.

---

## 3.4.3 Every class — the routine

### 🔴 1. At the start of class — get the new content and start your branch

```bash
git checkout main
git pull upstream main
git push origin main
git checkout -b day3_ranjan
```

| Command | What it does |
|---|---|
| `git checkout main` | Switch to your `main` branch |
| `git pull upstream main` | Download today's new chapter from the **instructor's** repository into your `main` |
| `git push origin main` | Update `main` on **your fork** on GitHub too |
| `git checkout -b day3_ranjan` | **Create** your branch for today and switch to it (`-b` = new branch). Use **your** class number and name |

Check where you are at any time:

```bash
git branch
```

The branch with the `*` next to it is the one you are on. **Before you change anything, make sure it says your day branch, not `main`.**

### ✍️ 2. During class and at home — make it your own

- add your own notes to the chapter's notes
- solve the code exercises and try the examples
- practise with small programs of your own
- add useful links and resources you found on the internet

### 💾 3. Save your branch to GitHub

```bash
git status
git add chapter-04-first-steps/my_notes.md chapter-04-first-steps/code/exercise1.py
git commit -m "Add day 3 notes and loop exercise solutions"
git push origin day3_ranjan
```

- `git add` the **specific files** you changed. Check them first with `git status`. (`git add .` also works, but naming the files makes you look at what you are saving.)
- Write a **one-line commit message** that says what you did. Commit as often as you like.
- `git push origin day3_ranjan` uploads **your branch** to your fork. The first push asks you to sign in through the browser, as in [3.3.3](./03-github-push-and-clone.md).

### 🔀 4. At the end of the day — merge your branch into `main`

When the day's work is done and pushed, bring it into your `main`, so your fork's `main` holds everything:

```bash
git checkout main
git merge day3_ranjan
git push origin main
```

| Command | What it does |
|---|---|
| `git checkout main` | Switch to your `main` |
| `git merge day3_ranjan` | Bring all of today's commits into `main` |
| `git push origin main` | Upload the updated `main` to your fork |

On GitHub, your fork's `main` now shows the instructor's content **plus** all your work. Your day branch also stays there, as a record of that day.

```mermaid
gitGraph
    commit id: "Day 3 content (from upstream)"
    branch day3_ranjan
    commit id: "My day 3 notes"
    commit id: "Solve loop exercises"
    checkout main
    merge day3_ranjan
    commit id: "Day 4 content (from upstream)"
    branch day4_ranjan
    commit id: "My day 4 notes"
```

### The whole routine on one screen

```mermaid
flowchart LR
    A["git checkout main"] --> B["git pull upstream main"]
    B --> C["git push origin main"]
    C --> D["git checkout -b day3_ranjan"]
    D --> E["Notes · code · practice"]
    E --> F["git add · git commit"]
    F --> G["git push origin day3_ranjan"]
    G --> H["git checkout main<br/>git merge day3_ranjan<br/>git push origin main"]
    H -.->|"next class"| A
```

### 🏠 5. At home — update an earlier day (no new branch)

Want to add notes or finish an exercise from a class you already had? **Don't create a new branch.** Go back to that day's branch, change it, and merge it again:

```bash
git status
git checkout day3_ranjan
# … change files and save …
git add chapter-04-first-steps/my_notes.md
git commit -m "Finish day 3 loop exercises"
git push origin day3_ranjan
git checkout main
git merge day3_ranjan
git push origin main
```

- Run `git status` first: if you have unsaved changes on another branch, commit and push them before you switch.
- `git checkout day3_ranjan` (without `-b`) switches to a branch that **already exists**.
- New branches (`git checkout -b`) are only for the **start of a class**.

---

## 3.4.4 The golden rule: push before you switch

> ⚠️ **Always commit and push your day branch _before_ you run `git checkout main`**, whether to merge or to start the next class.

Why?

- **Uncommitted changes can block the switch.** Git may stop with *"Your local changes would be overwritten by checkout"*, or carry your half-finished changes over to `main`.
- **Unpushed work lives only on your laptop.** If the laptop breaks or is lost, it is gone.
- Once your branch is pushed, switching is safe: your work is saved in its own branch, on your laptop and on GitHub.

Want to look at an earlier day's work? Switch to that branch (without `-b`, because it already exists):

```bash
git checkout day3_ranjan
```

---

### ⚠️ Common Pitfalls

**`remote: Permission to ranjanlamsal/python_101_tutorial.git denied` (error 403)**
You cloned the **instructor's** repository instead of your fork, so `origin` points to it. Point `origin` at your fork and add `upstream`:

```bash
git remote set-url origin https://github.com/YOUR-USERNAME/python_101_tutorial.git
git remote add upstream https://github.com/ranjanlamsal/python_101_tutorial.git
```

**`fatal: 'upstream' does not appear to be a git repository`**
You skipped Step 3. Run `git remote add upstream https://github.com/ranjanlamsal/python_101_tutorial.git`.

**`error: Your local changes to the following files would be overwritten by checkout`**
You tried to switch branches with unsaved work. Commit and push your day branch first, then switch.

**`fatal: a branch named 'day3_ranjan' already exists`**
You already created it. Switch to it without `-b`: `git checkout day3_ranjan`.

**I made changes while on `main` (forgot `git checkout -b`).**
If you haven't committed yet, create your branch now: `git checkout -b day3_ranjan`. Your uncommitted changes come with you. Then add, commit and push as usual.

**`CONFLICT (content): Merge conflict in …`** after `git pull upstream main` or `git merge`
You and the instructor changed the **same lines** of the same file. Git marks the clash in the file with `<<<<<<<`, `=======` and `>>>>>>>`. VS Code shows buttons above it: **Accept Current**, **Accept Incoming** or **Accept Both**. Choose, save the file, then `git add <file>` and `git commit`. To avoid conflicts, put your notes in **your own files** (for example `my_notes.md`) instead of editing the instructor's lines. If you're unsure, ask your instructor.

**A text editor opens after `git merge` or `git pull`.**
Git wants a message for the merge commit. Accept the default: in VS Code close the tab; in Vim press **Esc**, type `:wq`, **Enter**.

**My push says `Everything up-to-date`, but my files aren't on GitHub.**
You forgot to **commit** first. Run `git status`, then `git add` and `git commit`, then push again.

---

### ✅ Self-Check
1. What is the difference between `origin` and `upstream`?
2. Why do we **fork** instead of cloning the instructor's repository directly?
3. What four commands do you run at the start of every class?
4. What three commands merge your day branch into your `main`?
5. What must you always do before `git checkout main`?
6. How can you avoid merge conflicts with the instructor's content?

<details>
<summary><b>Answer</b></summary>

1. `origin` is **your fork** on GitHub (you push there). `upstream` is the **instructor's** repository (you pull new content from there).
2. A fork is your own copy that you are allowed to push to. You can't push to the instructor's repository.
3. `git checkout main` → `git pull upstream main` → `git push origin main` → `git checkout -b day<N>_<yourname>`.
4. `git checkout main` → `git merge day<N>_<yourname>` → `git push origin main`.
5. **Commit and push** your day branch.
6. Write your notes in your own files instead of changing the instructor's lines.

</details>

### 🚀 Learn more on your own

- Watch this Git and GitHub tutorial for beginners and follow along on your laptop: <https://www.youtube.com/watch?v=Ez8F0nW6S-w>
- **Sync fork button:** on your fork's GitHub page, **Sync fork → Update branch** does the same as `git pull upstream main` + `git push origin main`, but on GitHub. You still need `git pull origin main` on your laptop afterwards. Learn the commands first.

---

🎉 **Done!** You have your own copy of the course, a fresh branch for every class, and all your work merged and saved on GitHub.

**Next:** [Practice tasks (after class) →](./README.md#practice-after-class)
