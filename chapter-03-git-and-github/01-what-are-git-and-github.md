# 3.1 — What are Git and GitHub?

> **Goal of this section:** understand the problem that Git solves, learn the words **version control**, **commit** and **repository**, and know the difference between **Git** (a tool on your laptop) and **GitHub** (a website).

---

## 3.1.1 The problem — `essay_FINAL_really.docx`

Have you ever had a folder that looks like this?

```
📁 Assignments
   📄 essay.docx
   📄 essay_final.docx
   📄 essay_final2.docx
   📄 essay_FINAL_really.docx
   📄 essay_FINAL_really_USE_THIS_ONE.docx
```

This is how most people try to keep old versions of their work. It has many problems:

- **Which one is the latest?** You have to open each file to check.
- **What changed between them?** You can't easily tell.
- **Why did you change it?** Nobody remembers after a week.
- **Your laptop breaks or gets stolen** → every version is gone at once.
- **A friend edits a copy too** → now you have two different "final" versions and must join them by hand.

Code has the same problem — but worse. A program can have hundreds of files, and a single wrong character can break everything. Programmers need a better way.

---

## 3.1.2 Version control — a proper history of your work

**Version control** means keeping a record of every change to your files, so you can see the history and go back to any earlier version.

A program that does this is called a **version control system**. **Git** is the version control system that almost every software team in the world uses today. You installed it in Chapter 2.

With Git, instead of five copies of the essay, you have **one file** plus a **history** like this:

```
Mon  10:15   Write introduction
Mon  11:40   Add three main points
Tue  09:05   Fix spelling mistakes
Tue  14:30   Add conclusion
```

Each line is a saved version, with a short note saying what changed. You can open any of them at any time.

---

## 3.1.3 A commit — a save point with a message

In Git, each saved version is called a **commit**.

A **commit** is a **snapshot** (a photo) of all your project files at one moment, together with:
- a **message** that you write, explaining what changed (e.g. `Add conclusion`),
- **who** made it (your `user.name` and `user.email` from Chapter 2),
- **when** it was made,
- a unique **ID** — a short code like `a1b2c3d` that Git creates for you.

### 💡 Analogy — Save points in a video game

In a video game, you reach a **save point** before a hard level. If you lose, you don't start the whole game again — you go back to the last save point.

Commits are save points for your code. If you break something, you can go back to the last commit that worked.

There is one important difference: the game saves **automatically**, but Git **does not**. **You decide when to make a commit.** A good habit is to commit every time you finish a small piece of work that works.

> 💡 **Saving vs. committing:** pressing **Ctrl + S** saves the file to disk, like always. Making a **commit** is an extra step that records a version in Git's history. You will do both.

---

## 3.1.4 A repository — a folder that Git is watching

A **repository** (often shortened to **repo**) is a project folder that Git is tracking. "Tracking" means Git watches the files in that folder and keeps their history.

A normal folder becomes a repository when you run one command: `git init` (we do this in the next section). Git then creates a **hidden folder** called **`.git`** inside your project.

```
📁 python101            ← your project folder = the repository
   📁 .git              ← hidden: Git stores ALL the history here
   📄 hello.py
   📄 check_setup.py
```

- The **`.git`** folder is Git's "storeroom". Every commit you make is stored inside it.
- Its name starts with a dot (`.`), so your computer **hides** it by default.
- **Never edit or delete the `.git` folder by hand.** If you delete it, the whole history is gone — your files stay, but they are no longer a repository.

---

## 3.1.5 Git vs GitHub — they are not the same thing

Many beginners think Git and GitHub are one thing. They are two different things that work together.

| | **Git** | **GitHub** |
|---|---|---|
| What is it? | A **program** (a tool) | A **website** — <https://github.com> |
| Where does it live? | On **your laptop** | On the **internet** (on GitHub's computers) |
| What does it do? | Records the history of your project (commits) | **Hosts** (stores) copies of Git repositories online so you can back them up and share them |
| Needs internet? | **No** — works fully offline | **Yes** |
| Who makes it? | Free, open-source software | A company (owned by Microsoft) |

### 💡 Analogy — Photos on your phone vs. Google Photos

- The **camera app** on your phone takes photos and keeps them on the phone. That's **Git** — it works on your device, even with no internet.
- **Google Photos** (or iCloud) keeps a copy of your photos online, so they're safe if you lose the phone, and you can share an album with friends. That's **GitHub**.

You can use Git without GitHub. But GitHub without Git is not very useful — GitHub stores *Git* repositories.

```mermaid
flowchart LR
    A["💻 Your laptop<br/><b>Git</b><br/>python101 repository<br/>(full history)"] -- "upload<br/>(push)" --> B["🌐 GitHub.com<br/>online copy of<br/>python101"]
    B -- "download<br/>(clone / pull)" --> C["💻 Another laptop<br/>(yours, a friend's,<br/>or a lab computer)"]
```

GitHub is the most popular website of its kind, but not the only one. **GitLab** and **Bitbucket** do the same job. Once you know Git, you can use any of them. In this course we use **GitHub**.

---

## 3.1.6 Why this matters to you

1. **Backup.** Your code lives on your laptop **and** on GitHub. If your laptop breaks, gets stolen, or a file gets deleted by mistake, your work is safe.
2. **History.** You can see what you changed, when, and why — and go back to a version that worked.
3. **Teamwork.** Real software is built by teams. Git lets many people work on the same project without overwriting each other's work. You'll need this for group projects.
4. **Portfolio.** Your GitHub profile is a public page that shows your projects. When you apply for an **internship** or a **job** — for example at IT companies in Kathmandu — recruiters often ask for your GitHub link. A profile with regular, small commits shows that you actually write code.
5. **It's expected.** Using Git is a basic skill for almost every software job. Learning it in your first semester puts you ahead.

> From today, **every exercise** you do in this course goes into your `python101` repository and up to GitHub. By the end of the semester, you'll have a real history of your learning.

### ⚠️ Common Pitfalls
- **"Git and GitHub are the same."** No — Git is the tool on your laptop; GitHub is a website that stores copies of repositories.
- **"I pressed Ctrl + S, so it's in Git."** No — saving writes the file to disk. Only a **commit** records a version in Git's history.
- **"Git saves automatically."** No — **you** decide when to commit.
- **Deleting the hidden `.git` folder** to "clean up". That deletes the entire history.

### ✅ Self-Check
1. In one sentence, what is **version control**?
2. What three things does a commit record, besides the snapshot of your files?
3. What is the hidden `.git` folder, and why should you never delete it?
4. Your friend says, "I can't use Git today — the internet is down." Are they right? Why?
5. Name two websites other than GitHub that host Git repositories.

<details>
<summary><b>Answer</b></summary>

1. Version control is keeping a record of every change to your files, so you can see the history and go back to an earlier version.
2. Any three of: a **message** describing the change, **who** made it, **when** it was made, and a unique **ID**.
3. It is where Git stores the whole history (all commits) of the repository. If you delete it, the history is lost and the folder is no longer a repository.
4. **No.** Git works fully **offline** on your laptop. They only need the internet to **push** to or **pull** from GitHub.
5. **GitLab** and **Bitbucket**.

</details>

### 🚀 Going Further
- Git was created in **2005** by **Linus Torvalds** — the same person who created the Linux operating system — to manage the Linux source code.
- Git is called a **distributed** version control system: every copy of a repository (on your laptop, on GitHub, on a friend's laptop) contains the **full history**, not just the latest files.
- Look at a famous project on GitHub — for example Python itself at <https://github.com/python/cpython>. Click on **commits** to see thousands of save points made by people all over the world.

---

**Next:** [3.2 — Your First Repository →](./02-your-first-repository.md)
