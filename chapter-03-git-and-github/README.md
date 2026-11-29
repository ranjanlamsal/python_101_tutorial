# Chapter 3 — Git & GitHub

In Chapter 2 you installed Git. In this chapter you **use** it. You will turn your `python101` folder into a Git **repository**, save your work in **commits**, and put a copy online on **GitHub** — where it is backed up and where future employers can see it.

Then you start using the **course repository**, where your instructor publishes the notes, code and slides for every class: <https://github.com/ranjanlamsal/python_101_tutorial>. You **fork** it, work in a new **branch** every class, and **merge** your work into your own copy. From today, all your course work is saved on GitHub.

| Tool | What it is | Analogy |
|---|---|---|
| **Git** | A program on your laptop that keeps the history of your code | Save points in a video game |
| **GitHub** | A website that stores copies of Git repositories online | Google Photos for your code |

## Learning objectives

By the end of this chapter you should be able to:

1. Explain what **version control** is and why programmers use it.
2. Explain the difference between **Git** and **GitHub**.
3. Turn a folder into a repository with **`git init`**, and check it with **`git status`**.
4. Describe the **three areas**: working directory → staging area → repository.
5. Save your work with **`git add`** and **`git commit`**, and write a good commit message.
6. View your history with **`git log --oneline`** and changes with **`git diff`**.
7. Create an empty repository on GitHub and **push** your work to it.
8. **Clone** a repository from GitHub and **pull** new changes.
9. **Fork** the course repository and connect the instructor's repository as **`upstream`**.
10. Follow the class routine: pull new content, create a **day branch**, push it, and **merge** it into `main`.

## Before you start

- Git is installed and configured (`git config --global --list` shows your name and email) — see [Chapter 2.3](../chapter-02-setting-up-tools/03-install-git.md).
- You have a `python101` folder with `hello.py` and `check_setup.py` — see [Chapter 2.4](../chapter-02-setting-up-tools/04-first-program-and-checks.md).
- You have a **GitHub account**, or you'll create one in class (you need access to your email inbox).

## Read in this order

| # | Section | Key ideas | Time |
|---|---|---|---|
| 3.1 | [What are Git and GitHub?](./01-what-are-git-and-github.md) | version control, commit, repository, Git vs GitHub | ~15 min |
| 3.2 | [Your First Repository](./02-your-first-repository.md) | `git init`, `status`, the three areas, `add`, `commit`, `log`, `diff`, `.gitignore` | ~30 min |
| 3.3 | [GitHub: Push and Clone](./03-github-push-and-clone.md) | create a repo on GitHub, `remote`, `push`, signing in, `clone`, `pull` | ~30 min |
| 3.4 | [Your Class Routine: Fork, Branch, Merge](./04-class-routine.md) | fork, `upstream`, day branches, `checkout -b`, `merge`, push before you switch | ~30 min |

## Key vocabulary

| Term | Meaning |
|---|---|
| **Version control** | Keeping a record of every change to your files, so you can go back to any earlier version |
| **Git** | The version control program on your laptop |
| **GitHub** | A website that stores (hosts) Git repositories online. Others: GitLab, Bitbucket |
| **Repository (repo)** | A project folder that Git is tracking. Its history lives in the hidden `.git` folder |
| **Commit** | A save point: a snapshot of your files + a message, author, date and ID |
| **Working directory** | Your project folder — the files you see and edit |
| **Staging area** | The "waiting list" of changes that will go into the next commit (`git add` puts them there) |
| **Untracked / Modified** | A file Git has never saved / a file that changed since the last commit |
| **Remote** | A copy of your repository somewhere else, e.g. on GitHub |
| **origin** | The usual nickname for your repository's GitHub address |
| **Push** | Upload your commits from your laptop to the remote (GitHub) |
| **Pull** | Download new commits from the remote to your laptop |
| **Clone** | Download a full copy of a repository from GitHub, for the first time |
| **Branch** | A separate line of commits. `main` is the main one; you create a new day branch (e.g. `day3_ranjan`) every class |
| **Fork** | Your own copy of someone else's repository on GitHub, under your account |
| **upstream** | The usual nickname for the original repository you forked from (here: the instructor's) |
| **Merge** | Bring the commits of one branch into another, e.g. your day branch into `main` |
| **`.gitignore`** | A file that lists files and folders Git should never track (e.g. `__pycache__/`) |

## Command cheat sheet

| Command | What it does | When |
|---|---|---|
| `git init` | Turn the current folder into a repository | **Once** per project |
| `git status` | Show what has changed and what is staged | Any time you're unsure |
| `git add hello.py` | Stage one file | Before a commit |
| `git add .` | Stage **all** changes in this folder | Before a commit |
| `git commit -m "Add greeting"` | Save the staged changes as a commit | After `git add` |
| `git log --oneline` | Show the history, one line per commit | To check your commits |
| `git diff` | Show exactly what changed (not yet staged) | Before `git add` |
| `git remote add origin <url>` | Connect the repository to GitHub, nicknamed `origin` | **Once** per project |
| `git remote -v` | Show the saved GitHub address | When checking setup |
| `git push -u origin main` | First upload to GitHub, and remember where to push | **Once** per project |
| `git push` | Upload new commits to GitHub | After every commit (or session) |
| `git clone <url>` | Download a repository from GitHub | **Once** per repository |
| `git pull` | Download new commits from GitHub | When needed |
| `git remote add upstream <url>` | Connect the instructor's repository, nicknamed `upstream` | **Once**, after cloning your fork |
| `git checkout main` | Switch to the `main` branch | Start and end of every class |
| `git pull upstream main` | Get the instructor's new content | Start of every class |
| `git checkout -b day3_ranjan` | Create today's branch and switch to it | Start of every class |
| `git branch` | Show your branches; `*` marks the current one | Any time |
| `git push origin day3_ranjan` | Upload your day branch to your fork | Before switching branches |
| `git merge day3_ranjan` | Bring the day's work into `main` (run on `main`) | End of every class |

**The daily loop:** edit & save → `git add .` → `git commit -m "..."` → `git push`

**The class routine** (details in [3.4](./04-class-routine.md)):

```bash
# start of class
git checkout main
git pull upstream main
git push origin main
git checkout -b day3_ranjan
# … notes, code, practice …
git add <files>
git commit -m "Add day 3 notes"
git push origin day3_ranjan
# end of the day
git checkout main
git merge day3_ranjan
git push origin main
```

## Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `fatal: not a git repository` | Terminal is in the wrong folder, or no `git init` | `pwd`, then `cd` into `python101` (or open the folder in VS Code and use its terminal) |
| `Author identity unknown` | Git doesn't know your name/email | Run the `git config --global user.name/user.email` commands from [Chapter 2.3](../chapter-02-setting-up-tools/03-install-git.md) |
| `nothing to commit` but you changed a file | File not saved | Ctrl/Cmd + S, then `git add` again |
| A strange editor opens after `git commit` | Forgot `-m "..."` | In Vim: **Esc**, type `:q!`, **Enter**. Then run `git commit -m "message"` |
| Terminal shows `:` or `(END)` and won't type | Git is showing a long list page by page | Press **`q`** |
| `src refspec main does not match any` | No commits yet | Commit first, then push |
| `Password authentication is not supported` | Typed your password, or pushed from a terminal outside VS Code | Run `git push` in **VS Code's terminal** and sign in through the browser |
| `! [rejected] … (fetch first)` | GitHub repo was created with a README | `git pull --rebase origin main`, then `git push -u origin main` |
| `remote origin already exists` | Ran `git remote add` twice | `git remote set-url origin <correct-url>` |
| `Repository not found` | Typo in the URL, or GitHub repo not created yet | Check the URL on GitHub, then `git remote set-url origin <url>` |
| Committed, but files aren't on GitHub | Forgot to push | `git push` |
| `Permission … denied` (403) when pushing the course repository | You cloned the instructor's repository, not your fork | `git remote set-url origin https://github.com/YOUR-USERNAME/python_101_tutorial.git` — see [3.4](./04-class-routine.md) |
| `'upstream' does not appear to be a git repository` | `upstream` not added yet | `git remote add upstream https://github.com/ranjanlamsal/python_101_tutorial.git` |
| `Your local changes … would be overwritten by checkout` | Switching branches with unsaved work | Commit and push your day branch first |
| `CONFLICT … Merge conflict in …` | You and the instructor changed the same lines | Pick a version in VS Code, save, `git add`, `git commit` — see [3.4](./04-class-routine.md) |
| VS Code shows thousands of changed files | `git init` was run in your home folder or Desktop | Stop — ask the instructor before doing anything else |

## Practice (after class)

1. **Daily loop practice.** In `python101`, create `favourites.py` that prints your three favourite movies (one `print` per line). Commit it. Then add a fourth movie and commit again. Push. Check both commits appear on GitHub.
2. **Read before you add.** Change one line in `about_me.txt`. Before staging, run `git status` and `git diff` and write down (on paper) what each one told you. Then add, commit and push.
3. **Fix the messages.** Which of these are good commit messages? `fixed`, `Add function to greet user`, `aaaa`, `Fix typo in welcome message`, `final`. Rewrite the bad ones for a change that "corrects the price in the shopping bill program".
4. **Set up the course repository.** Fork <https://github.com/ranjanlamsal/python_101_tutorial>, clone your fork into `Documents` (*not* inside `python101`), and add `upstream`. Then do one full class routine: create `day3_yourname`, add a file `my_notes.md` with three things you learned today, commit, push the branch, and merge it into `main`.
5. **Learn more.** Watch the Git and GitHub tutorial for beginners and follow along: <https://www.youtube.com/watch?v=Ez8F0nW6S-w>
6. **Share your profile.** Send your GitHub profile link (`https://github.com/YOUR-USERNAME`) to the instructor.

<details>
<summary><b>Answer to 3</b></summary>

Good: `Add function to greet user`, `Fix typo in welcome message`. Bad: `fixed`, `aaaa`, `final` — they don't say what changed. A better message: `Fix price in shopping bill`.

</details>

## Done when…

- Your GitHub page at `https://github.com/YOUR-USERNAME/python101` shows `hello.py`, `check_setup.py`, `about_me.txt` and `.gitignore`, with at least **five** clear commits.
- Your fork `https://github.com/YOUR-USERNAME/python_101_tutorial` has your day branch, and its `main` contains your merged `my_notes.md`.
