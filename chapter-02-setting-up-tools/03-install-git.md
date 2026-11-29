# 2.3 — Installing Git

## What is Git, and why install it now?

**Git** is a **version control system**: it keeps a history of every change you make to your code, like a "save game" system. You can go back to an earlier version, see what changed, and work with other people on the same code without overwriting each other.

**GitHub** is a website that stores Git projects online — so your code is backed up, you can share it, and employers can see your work. (Git = the tool on your laptop. GitHub = the website.)

We install Git **today** so everything is ready; we learn to *use* it in Chapter 3. Every professional developer uses Git daily.

> 💡 **Analogy:** writing an essay and saving `essay_final.docx`, `essay_final2.docx`, `essay_FINAL_really.docx`… Git does this properly — one file, a full history, with a note on each change saying what you did.

Download page: **<https://git-scm.com/downloads>**

---

## Windows

1. Go to **<https://git-scm.com/downloads/win>** and download the **64-bit Git for Windows Setup**.
2. Run the installer. There are **many** screens — **keep the default on every screen except these two:**

   | Screen | Choose |
   |---|---|
   | **Choosing the default editor used by Git** | **Use Visual Studio Code as Git's default editor** |
   | **Adjusting the name of the initial branch in new repositories** | **Override the default branch name for new repositories** → type `main` |

   (On *"Adjusting your PATH environment"*, make sure the **recommended** option — *Git from the command line and also from 3rd-party software* — is selected. It is the default.)
3. Click **Install**, then **Finish**.

You also get **Git Bash**, a Linux-style terminal for Windows. You don't need it for this course — PowerShell or the VS Code terminal is fine.

## macOS

macOS installs Git as part of Apple's **Command Line Developer Tools**. Open Terminal and type:

```bash
git --version
```

- If it prints a version like `git version 2.x.x` → Git is already installed. ✅
- If a popup says *"The git command requires the command line developer tools"* → click **Install**, accept, and wait (it can take 5–15 minutes). Then run `git --version` again.

(If you use Homebrew, `brew install git` also works.)

## Linux

```bash
# Ubuntu / Debian / Mint
sudo apt install git

# Fedora
sudo dnf install git

# Arch / Manjaro
sudo pacman -S git
```

---

## Verify (all systems)

Open a **new** terminal:

```bash
git --version
```

✅ You should see something like `git version 2.5x.x`.

---

## Tell Git who you are (one-time setup)

Git attaches your name and email to every change you save. Set them once — use **your own name**, and the email you will use (or already use) for GitHub:

```bash
git config --global user.name "Your Full Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

Check it worked:

```bash
git config --global --list
```

You should see your `user.name`, `user.email` and `init.defaultbranch=main` in the list.

> These commands print **nothing** when they succeed. In the terminal, no message usually means *no problem*.

### 🚀 Homework — create a GitHub account
Go to **<https://github.com>** and sign up with the **same email** you used above. Pick a professional username (e.g. your name) — you may show this profile to employers one day. We connect it to Git in Chapter 3.

### ⚠️ Common Pitfalls
- **`'git' is not recognized`** (Windows) → open a **new** terminal. If it still fails, re-run the installer and keep the recommended PATH option.
- **Forgot the quotes** around your name: `git config --global user.name Ram Sharma` saves only `Ram`. Use `"Ram Sharma"`.
- **Typo in email** → just run the same command again with the correct value; it overwrites the old one.

---

**Next:** [2.4 — Your First Program & Final Checks →](./04-first-program-and-checks.md)
