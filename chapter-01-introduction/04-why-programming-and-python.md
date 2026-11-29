# 1.4 — Why Programming? Why Python?

> **Goal of this section:** know *why* you are spending this semester learning to program, what careers it opens up, and why we chose Python as your first language.

---

## 1.4.1 Why learn programming at all?

### 1. Every field now runs on software
Banks, hospitals, airlines, mobile wallets like eSewa and Khalti, ride-sharing apps, online shopping, government services, farming, cricket analytics — all of them run on software written by programmers. Whatever career you choose, you will work with software. Knowing how it's built puts you on the side that *makes* the tools, not just the side that *uses* them.

### 2. It teaches you to think clearly
Programming trains **computational thinking**:
- **Decomposition** — breaking a big problem into small pieces
- **Pattern recognition** — noticing "I've solved something like this before"
- **Abstraction** — ignoring unimportant details
- **Algorithms** — writing precise, step-by-step solutions

These skills help in maths, business, science — and everyday life.

### 3. It lets you automate boring work
Rename 500 photos, send the same email to 100 people with their own names, combine 30 Excel sheets into one, check a website every hour for exam results — a short program can do in seconds what would take you a full day by hand.

### 4. You can build your own ideas
A website for your family business, an app for your club, a game, a bot — once you can program, you don't have to wait for someone else to build it.

---

## 1.4.2 Career scope of programming

| Career path | What they do | Common languages / tools |
|---|---|---|
| **Software / Web Developer** | Build websites, web apps and backend systems | Python, JavaScript, Java, PHP |
| **Mobile App Developer** | Build Android / iOS apps | Kotlin, Swift, Dart (Flutter) |
| **Data Analyst** | Turn data into reports and business decisions | Python, SQL, Excel, Power BI |
| **Data Scientist / ML Engineer** | Build models that predict and learn from data | **Python**, SQL |
| **AI Engineer** | Build products using AI models and LLMs | **Python** |
| **DevOps / Cloud Engineer** | Automate deployment and run servers in the cloud | **Python**, Bash, Linux, AWS |
| **QA / Test Automation Engineer** | Write programs that test other programs | **Python**, Java, Selenium |
| **Cybersecurity Analyst** | Protect systems; find and fix weaknesses | **Python**, Linux, networking |
| **Game Developer** | Build games | C#, C++ |
| **Embedded / IoT Developer** | Program small devices: sensors, robots, smart devices | C, C++, MicroPython |

**In Nepal specifically:** the IT sector is one of the fastest growing industries, with many software companies in Kathmandu building products for clients in the USA, Europe, Australia and Japan. Programming is also one of the few skills that lets you **work remotely or freelance** for international clients without leaving the country.

> 💬 **Honest note:** a degree alone doesn't get you a programming job — **skills and projects do.** The good news is that you can start building both from this course onwards. Chapter 17 (Career Roadmap) covers how.

---

## 1.4.3 Why Python as your first language?

### 1. It reads almost like English
Here's a program that prints "Hello, World!" in three languages:

**Java**
```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

**C**
```c
#include <stdio.h>

int main() {
    printf("Hello, World!\n");
    return 0;
}
```

**Python**
```python
print("Hello, World!")
```

Less to type means **less to get wrong**, and more time spent learning to *think* like a programmer instead of fighting the language.

### 2. It's used for almost everything

| Area | What Python is used for | Popular tools |
|---|---|---|
| AI & Machine Learning | Training models, chatbots, image recognition | PyTorch, TensorFlow, scikit-learn |
| Data Science | Analysing and visualising data | pandas, NumPy, Matplotlib |
| Web Development | Backend of websites and APIs | Django, Flask, FastAPI |
| Automation & Scripting | Automating files, Excel, emails, browsers | built-in modules, openpyxl, Selenium |
| Cybersecurity | Security tools and scripts | Scapy, many open-source tools |
| Science & Research | Physics, biology, astronomy, finance | SciPy, Jupyter |

Companies such as Google, Instagram, Netflix, Spotify and Dropbox, and organizations like NASA, use Python in their systems.

### 3. It's the language of AI
Almost all modern AI and machine-learning work is done in Python. If you are interested in AI, Python is the most direct starting point.

### 4. Huge community, free, and open source
Python is free to use. It is consistently ranked among the most popular programming languages in the world, so for almost any problem you face, someone has already asked the question online — and someone has already written a library to help.

### 5. Skills transfer to other languages
Variables, conditions, loops, functions and objects exist in *every* language. Learn them well in Python, and picking up Java, JavaScript or C later becomes much easier.

### Honest trade-offs
No language is perfect. Python:
- runs **slower** than compiled languages like C or Go (rarely a problem for what we'll do);
- is **not the usual choice** for mobile apps or for code that runs inside the web browser (those use Kotlin/Swift and JavaScript).

---

## 1.4.4 What you will be able to do by the end of this course

- Write programs that take input, make decisions and repeat tasks
- Organize data with lists and dictionaries
- Save and read data from files
- Design programs using classes and objects (OOP)
- Train a tiny machine-learning model
- Run a tiny web application on your own laptop
- Know which path to take next

### ✅ Self-Check
1. Name two things in your daily life that run on software written by programmers.
2. Give two reasons Python is a good *first* language.
3. Name one thing Python is *not* commonly used for.

<details>
<summary><b>Answer</b></summary>

1. Any two: mobile banking / eSewa / Khalti, social media apps, ride-sharing apps, online exam results, ATMs, Google Maps …
2. Any two: simple, English-like syntax; used in many fields (AI, data, web, automation); huge community and free libraries; skills transfer to other languages.
3. Mobile apps, or code running inside the web browser (frontend). (Speed-critical programs such as game engines are also usually written in C/C++.)

</details>

---

**Next chapter:** [Chapter 2 — Setting Up Your Tools →](../chapter-02-setting-up-tools/README.md)
