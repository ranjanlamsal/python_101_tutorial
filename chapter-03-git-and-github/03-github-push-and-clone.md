# 3.3 — GitHub: Push and Clone

> **Goal of this section:** put a copy of your `python101` repository on GitHub (**push**), learn the daily loop you'll use all semester, and download code from GitHub (**clone** and **pull**).

---

## 3.3.1 Your GitHub account

If you created your account as homework — great, skip to 3.3.2. If not, do it now:

1. Go to **<https://github.com>** → **Sign up**.
2. Use the **same email** you gave Git in Chapter 2 (`git config --global user.email`). This links your commits to your profile.
3. Choose a **strong password** that you don't use anywhere else.
4. Choose a **professional username**. Employers will see it one day.
   - ✅ `ram-sharma`, `sitathapa`, `aayush-kc`
   - ❌ `coolboy420`, `killer_gamer`, `xx_rambo_xx`
5. Complete the puzzle and **verify your email** — GitHub sends a code to your inbox; type it in.

> GitHub may later ask you to turn on **two-factor authentication (2FA)** — an extra code from an app on your phone when you sign in. This is normal and keeps your account safe. Follow the steps on screen.

---

## 3.3.2 Create an empty repository on GitHub

### 🔴 LIVE DEMO — Make the online home for `python101`

1. On GitHub, click the **+** at the top right → **New repository**.
2. Fill in:

   | Field | What to choose |
   |---|---|
   | **Repository name** | `python101` |
   | **Description** | `My work for Python 101 at Southwestern College` (optional) |
   | **Visibility** | **Public** |
   | **Add README** | **Off / unticked** ⚠️ |
   | **.gitignore** | **None** (No .gitignore) |
   | **License** | **None** (No license) |

3. Click **Create repository**.

> ⚠️ **Why must the repository be empty?** Your laptop already has commits. If GitHub also creates a README, GitHub has a commit that your laptop doesn't. Then the two histories don't match, and your first push is **rejected**. Starting empty avoids this. (If it already happened, see the pitfalls below — it's easy to fix.)

4. GitHub now shows a **Quick setup** page. Make sure **HTTPS** is selected and click the **copy** button next to the address. It looks like:

```
https://github.com/YOUR-USERNAME/python101.git
```

---

## 3.3.3 Connect your laptop to GitHub and push

Go back to VS Code. Open the terminal **inside VS Code** (**Terminal → New Terminal**) and check you're in `python101` with `pwd`.

### 🔴 LIVE DEMO — The first push

Type these three commands. Replace `YOUR-USERNAME` with **your** username — or just paste the address you copied:

```bash
git remote add origin https://github.com/YOUR-USERNAME/python101.git
git branch -M main
git push -u origin main
```

What each line does:

| Command | Meaning |
|---|---|
| `git remote add origin <url>` | "Remember this GitHub address, and call it **`origin`**." A **remote** is a copy of your repository somewhere else (on GitHub). **`origin`** is just a **nickname** for that address, so you don't type the long URL every time. |
| `git branch -M main` | Make sure your branch is called `main`. Yours already is (Chapter 2 setup), so this changes nothing — GitHub shows it to be safe. |
| `git push -u origin main` | **Upload** your commits from your `main` branch to `origin` (GitHub). **`-u`** means "remember this" — after today you only type **`git push`**. |

### Signing in — the first time only

The first time you push, GitHub needs to know it's really you.

> ⚠️ **GitHub does NOT accept your account password in the terminal.** Don't type your password if the terminal asks for it.

The beginner-friendly way works on Windows, macOS and Linux — **run `git push` inside VS Code's terminal**:

1. VS Code shows a pop-up: *"The extension 'GitHub' wants to sign in using GitHub."* → click **Allow**.
2. Your **web browser** opens on a GitHub page. Sign in if asked, then click **Authorize** (or **Continue**).
3. If the browser asks to **open Visual Studio Code**, click **Open**.
4. Come back to VS Code. The push continues and finishes by itself.

**On Windows**, you may see a **Git Credential Manager** window instead (it comes with Git for Windows). Choose **Sign in with your browser**, click **Authorize** in the browser, and come back. That is also fine.

Either way, the sign-in is **remembered**. Next time, `git push` just works. **On macOS and Linux, keep running `git push` from VS Code's terminal**: that is where the sign-in is stored. (On Windows, Git Credential Manager remembers it for every terminal.)

A successful push looks like this:

```
Enumerating objects: 9, done.
Counting objects: 100% (9/9), done.
Delta compression using up to 8 threads
Compressing objects: 100% (7/7), done.
Writing objects: 100% (9/9), 1.52 KiB | 1.52 MiB/s, done.
Total 9 (delta 1), reused 0 (delta 0), pack-reused 0
To https://github.com/YOUR-USERNAME/python101.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

What to observe:
- `* [new branch] main -> main` — your `main` branch now exists on GitHub too.
- `set up to track 'origin/main'` — this is what `-u` did. Git now remembers where to push.

**Now refresh the GitHub page in your browser.** 🎉 You'll see `hello.py`, `check_setup.py`, `about_me.txt` and `.gitignore`. Click **commits** (the clock icon) to see every commit you made — with your messages.

---

## 3.3.4 The daily loop

From now on, **every time** you finish a piece of work in `python101`:

```bash
git add .
git commit -m "Describe what you changed"
git push
```

```mermaid
flowchart LR
    A["✍️ Edit & save<br/>in VS Code"] --> B["git add .<br/>(stage)"]
    B --> C["git commit -m '...'<br/>(save point on<br/>your laptop)"]
    C --> D["git push<br/>(upload to<br/>GitHub)"]
    D --> A
```

> 💡 **Remember:** `git commit` saves history **on your laptop only**. Your work is on GitHub only after **`git push`**. Commit often; push at least at the end of every class and every practice session.

---

## 3.3.5 Getting code FROM GitHub — `clone` and `pull`

So far, code went **up** (laptop → GitHub). Code can also come **down**:

| Command | What it does | How often |
|---|---|---|
| `git clone <url>` | Downloads a **whole** repository (all files **and** history) into a **new folder**. The folder is already a repository, with `origin` set, so you don't need `git init`. | **Once** per repository |
| `git pull upstream main` | Downloads only the **new** commits from a repository into one you already cloned. | Every class |

You will use both with the **course repository**, where your instructor puts the notes, code and slides for every class:

**<https://github.com/ranjanlamsal/python_101_tutorial>**

You'll **fork** it (make your own copy on GitHub), **clone your fork**, and **pull** the instructor's new content into it every class. That is the next section, [3.4 — Your class routine](./04-class-routine.md).

---

### ⚠️ Common Pitfalls

**`fatal: not a git repository (or any of the parent directories): .git`**
You're in the wrong folder, or you forgot `git init`. Run `pwd`, then `cd` into `python101` (or open the folder in VS Code and use a new terminal there).

**`Author identity unknown` / `*** Please tell me who you are.`**
Run the `git config --global user.name "..."` and `git config --global user.email "..."` commands from [Chapter 2.3](../chapter-02-setting-up-tools/03-install-git.md), then commit again.

**`error: src refspec main does not match any`**
You have **no commits yet** — there is nothing to push. Make a commit first (`git add .` then `git commit -m "..."`), then push again.

**`remote: Invalid username or token. Password authentication is not supported for Git operations.`** (followed by `fatal: Authentication failed`)
You typed your GitHub password, or you ran `git push` in a normal terminal outside VS Code (on macOS/Linux). Close that terminal, open the folder in **VS Code**, and run `git push` in **VS Code's terminal** — the sign-in pop-up will appear. If no pop-up appears, open a new terminal with **Terminal → New Terminal** and try again.

**`! [rejected]  main -> main (fetch first)`** with `Updates were rejected because the remote contains work that you do not have locally`
You created the GitHub repository **with a README**, so GitHub has a commit your laptop doesn't. Bring it down first, then push:

```bash
git pull --rebase origin main
git push -u origin main
```

**`error: remote origin already exists.`**
You already ran `git remote add`. If the address was wrong (for example, you left `YOUR-USERNAME` in it), fix it with:

```bash
git remote set-url origin https://github.com/YOUR-USERNAME/python101.git
```

Check the saved address with `git remote -v`.

**`remote: Repository not found.`**
The address is wrong (a typo in the username or repository name), or you didn't create the repository on GitHub yet. Check the URL on GitHub, then use `git remote set-url origin <correct-url>`.

**"I committed but my files aren't on GitHub."**
You forgot **`git push`**. Commits stay on your laptop until you push.

**Cloned the course notes *inside* `python101`.**
Now you have a repository inside a repository, which confuses Git. Close VS Code, move the course notes folder out of `python101` (to `Documents`), and reopen.

**Putting private information in a public repository.**
Anyone on the internet can see a **Public** repository. Never commit passwords, phone numbers, or other private information.

---

### ✅ Self-Check
1. Why do we create the GitHub repository **without** a README?
2. What is `origin`?
3. What does the `-u` in `git push -u origin main` do?
4. You type `git push` and the terminal asks for your password. What should you do instead?
5. Write the three commands of the daily loop, in order.
6. What is the difference between `git clone` and `git pull`?
7. What is the address of the course repository?

<details>
<summary><b>Answer</b></summary>

1. Your laptop already has commits. A README on GitHub would be a commit your laptop doesn't have, so the first push would be **rejected**.
2. A **nickname** for the address of your repository on GitHub (the remote), so you don't have to type the full URL.
3. It makes Git **remember** that your `main` branch goes to `origin/main`, so next time you only type `git push` (and `git pull`).
4. Don't type the password — GitHub won't accept it. Run `git push` in **VS Code's terminal** and sign in through the browser pop-up (or choose **Sign in with your browser** in Git Credential Manager on Windows).
5. `git add .` → `git commit -m "message"` → `git push`.
6. `git clone` downloads a whole repository for the **first time** (once). `git pull` downloads only the **new** changes into a repository you already have.
7. <https://github.com/ranjanlamsal/python_101_tutorial>

</details>

### 🚀 Going Further
- **Make your profile look good:** add a profile photo and a short bio on GitHub. Pin your best repositories to your profile page.
- **A README for your repository:** create `README.md` in `python101` (a short description of the repo), then add, commit and push. GitHub shows it on the repository's front page.
- **`git remote -v`** shows which GitHub address `origin` points to.
- **SSH keys** are another way to sign in to GitHub from the terminal, popular with professionals. Search for *"GitHub connecting with SSH"* in GitHub's documentation.
- **GitHub Desktop** (<https://desktop.github.com>) is a free app with buttons for all of this. Useful later, but learn the commands first.
- **GitHub Student Developer Pack** (<https://education.github.com/pack>): free tools for verified students. You can apply with your college ID or college email.

---

🎉 **Done!** Your code now lives on your laptop **and** on GitHub.

**Next:** [3.4 — Your class routine →](./04-class-routine.md)
