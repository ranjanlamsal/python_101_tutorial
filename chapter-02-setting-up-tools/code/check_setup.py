"""
Chapter 2 — setup checker.

Run it from a terminal:
    Windows:        python check_setup.py
    macOS / Linux:  python3 check_setup.py

It checks that Python, Git and VS Code are installed and tells you what to fix.
You don't need to understand this code yet — just run it and read the result.
"""

import platform
import shutil
import subprocess
import sys

MIN_PYTHON = (3, 10)
problems = 0


def tool_version(command):
    """Return the first line printed by `<command> --version`, or None if it isn't installed."""
    path = shutil.which(command)
    if path is None:
        return None
    try:
        result = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=20)
        output = (result.stdout or result.stderr).strip()
        return output.splitlines()[0] if output else "installed"
    except (OSError, subprocess.SubprocessError):
        return "installed (could not read version)"


print()
print("Python 101 — setup check")
print("-" * 40)
print(f"Computer:  {platform.system()} {platform.release()} ({platform.machine()})")
print()

# 1. Python
version = sys.version.split()[0]
if sys.version_info >= MIN_PYTHON:
    print(f"[OK]       Python {version}")
else:
    problems += 1
    print(f"[PROBLEM]  Python {version} is too old — install the latest Python 3 (see 2.1)")

# 2. Git
git = tool_version("git")
if git:
    print(f"[OK]       {git}")
    name = subprocess.run(["git", "config", "--global", "user.name"], capture_output=True, text=True).stdout.strip()
    email = subprocess.run(["git", "config", "--global", "user.email"], capture_output=True, text=True).stdout.strip()
    if name and email:
        print(f"           Git user: {name} <{email}>")
    else:
        problems += 1
        print("[PROBLEM]  Git doesn't know your name/email yet — run the git config commands in 2.3")
else:
    problems += 1
    print("[MISSING]  Git — install it (see 2.3), then open a NEW terminal")

# 3. VS Code ('code' command)
code = tool_version("code")
if code:
    print(f"[OK]       VS Code {code}")
else:
    problems += 1
    print("[MISSING]  'code' command — install VS Code (see 2.2).")
    print("           On macOS: Cmd+Shift+P -> 'Shell Command: Install 'code' command in PATH'")

print("-" * 40)
if problems == 0:
    print("All good! Your laptop is ready for Python 101.")
else:
    print(f"{problems} thing(s) to fix. Fix them, open a NEW terminal, and run this again.")
print()
