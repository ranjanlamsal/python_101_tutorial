# 1.1 — How a Computer Works

> **Goal of this section:** by the end, you should be able to explain to a friend what happens inside a computer when you type a letter on the keyboard and it appears on the screen — and why everything inside a computer is just 0s and 1s.

---

## 1.1.1 What is a computer?

A computer is a machine that **takes in data, processes it by following instructions, and gives out a result.** It can also **store** data to use later.

```mermaid
flowchart LR
    I["⌨️ INPUT<br/>keyboard, mouse,<br/>camera, microphone"] --> P["🧠 PROCESS<br/>CPU follows<br/>instructions"]
    P --> O["🖥️ OUTPUT<br/>screen, speaker,<br/>printer"]
    P <--> S["💾 STORAGE<br/>RAM, SSD/HDD"]
```

This is called the **Input → Process → Output (IPO)** model. Every computer — your phone, a laptop, an ATM, a smart TV, even a digital washing machine — follows it.

**Example — a calculator app:**

| Step | What happens |
|---|---|
| Input | You type `25 + 17` |
| Process | The CPU adds the two numbers |
| Output | `42` appears on the screen |
| Storage | The calculator remembers the last result for the next calculation |

### 💡 Analogy — The kitchen

Think of a computer as a **kitchen in a momo restaurant**:

| Kitchen | Computer | What it does |
|---|---|---|
| The cook | **CPU** (Central Processing Unit) | Does the actual work, one step at a time, very fast |
| The work table | **RAM** (memory) | Holds what is being worked on *right now*. Small, fast, **cleared at closing time** (when power goes off) |
| The store room | **Storage** (SSD / hard disk) | Holds everything long-term. Large, slower, **keeps things even when the power is off** |
| The recipe | **Program** | The step-by-step instructions the cook follows |
| Ingredients / momos served | **Input / Output** | What comes in, and what goes out |

The cook can't cook directly from the store room — ingredients must first be brought to the table. In the same way, **a program and its data must be loaded from storage into RAM before the CPU can work on them.** This is why opening a big app takes a few seconds: it is being copied from storage into memory.

### ⚠️ Common Pitfalls
- **Confusing RAM with storage.** "My laptop has 8 GB RAM and 512 GB SSD" — the RAM is the work table (temporary), the SSD is the store room (permanent). When a laptop "runs out of memory", it's the RAM that's full, not the disk.
- **Thinking the computer "understands" things.** It doesn't. It follows instructions extremely fast — but only the instructions it is given.

---

## 1.1.2 Why computers only understand 0 and 1

Inside a computer chip there are **billions of tiny electronic switches** called **transistors**. Each switch can be in only one of two states:

| State | Electricity | We write it as |
|---|---|---|
| OFF | no (or low) voltage | `0` |
| ON | voltage present | `1` |

Because each switch has only two possible states, computers use a number system with only two digits — **0 and 1**. This is called **binary**.

### 💡 Analogy — Light bulbs

Imagine a row of 8 light bulbs. Each can be on or off. With one bulb you can show 2 different patterns (on, off). With 2 bulbs, 4 patterns. With 8 bulbs, **256 different patterns**. If we agree that each pattern *means* something — a number, a letter, a colour — we can represent anything with enough bulbs.

That is exactly what a computer does.

### Bits and bytes

| Name | Size | Example |
|---|---|---|
| **bit** (binary digit) | a single 0 or 1 | `1` |
| **nibble** | 4 bits | `1011` |
| **byte** | 8 bits | `01000001` |
| **kilobyte (KB)** | 1,024 bytes | a short text file |
| **megabyte (MB)** | 1,024 KB | a photo from your phone (~3–5 MB) |
| **gigabyte (GB)** | 1,024 MB | a full-length HD movie (~1–4 GB) |
| **terabyte (TB)** | 1,024 GB | a large external hard disk |

> **Why 1,024 and not 1,000?** Because computers count in powers of 2, and 2¹⁰ = 1,024 is the closest to 1,000. (Hard-disk companies often use 1,000 instead — that's why your "512 GB" disk shows a little less in your computer.)

### ✅ Self-Check
1. Your phone has "8 GB RAM, 128 GB storage". You take a photo. Where is the photo kept after you switch off the phone?
2. How many different patterns can 3 bits make? List them.

<details>
<summary><b>Answer</b> (try first, then click)</summary>

1. In **storage** (the 128 GB). RAM is cleared when the power goes off.
2. **8 patterns** (2 × 2 × 2 = 2³): `000, 001, 010, 011, 100, 101, 110, 111`.
   General rule: **n bits can make 2ⁿ patterns.**

</details>

---

## 1.1.3 How a computer communicates

"Communication" for a computer happens at three levels. At every level, what is actually moving is the same thing: **bits — 0s and 1s — carried as signals.**

### (a) Inside the computer

The CPU, RAM and storage are connected by tiny copper wires on the motherboard called a **bus**. Bits travel along these wires as electrical signals (voltage high = 1, voltage low = 0). A **clock** inside the CPU ticks billions of times per second (that's what "3.2 GHz" means — 3.2 billion ticks per second), and on every tick, data can move or an instruction can be done.

### (b) Between you and the computer

What happens when you press the letter **A** on your keyboard?

```mermaid
sequenceDiagram
    participant You
    participant Keyboard
    participant OS as Operating System
    participant App as App (e.g. Notepad)
    participant Screen
    You->>Keyboard: press "A"
    Keyboard->>OS: sends a code (bits) for that key
    OS->>App: "the user typed A" (character code 65)
    App->>OS: draw the letter A at the cursor
    OS->>Screen: turn on these pixels
    Screen->>You: you see "A"
```

The keyboard doesn't send the *letter* A — it sends a **number** (in binary) that means "this key was pressed". Every step in between is translating one set of numbers into another, until finally pixels on the screen light up in the shape of an A.

The **Operating System** (Windows, macOS, Linux, Android, iOS) is the manager in the middle: it talks to the hardware so that apps don't have to.

### (c) Between computers — networks

When you send a message on Messenger or Viber from Kathmandu to a friend in Pokhara:

1. Your message is turned into bits.
2. The bits are cut into small pieces called **packets**. Each packet is labelled with the **IP address** (like a postal address) of where it's going.
3. Packets travel through Wi-Fi (radio waves), cables (electric signals) and fibre-optic lines (pulses of light) — passing through many routers on the way, like letters passing through post offices.
4. Your friend's phone collects all the packets, puts them back in order, and turns the bits back into your message.

Both devices follow the same **protocols** — agreed rules for how to talk (for example **HTTP** for web pages, **TCP/IP** for delivering packets). A protocol is like a shared language: if both sides don't follow the same one, they can't understand each other.

> **Key idea:** whether it's inside the chip, from your keyboard, or across the world — it's always **0s and 1s, plus agreed rules about what they mean.**

### ✅ Self-Check
1. When you press a key, does the keyboard send the letter itself to the computer? What does it send?
2. What is a protocol, in one sentence?

<details>
<summary><b>Answer</b></summary>

1. No — it sends a **number** (as bits) that identifies the key. Software turns that number into a letter.
2. A protocol is **a set of agreed rules** that two devices follow so they can understand each other's data.

</details>

---

**Next:** [1.2 — Number Systems & How Data is Stored →](./02-number-systems-and-data.md)
