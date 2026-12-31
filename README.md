[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-Kajotte--Studio-ea4aaa?style=for-the-badge&logo=github-sponsors)](https://kajotte-studio.com/support_en.html)

# Kajotte Studio: Terminal Colors
kajotte-studio-tools

![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-stable-brightgreen)
![Release](https://img.shields.io/github/v/release/Kajotte-studio/Python-colors?include_prereleases&label=Release&color=blue)
<img src="https://img.shields.io/badge/License-MIT-black?style=flat-square" alt="MIT License" />

![Dependabot](https://img.shields.io/badge/Dependabot-Active-0250a3?style=flat&logo=dependabot)
![Security Policy](https://img.shields.io/badge/Security-Policy%20Active-success?style=flat&logo=github-security)
[![Python Quality Check](https://github.com/Kajotte-studio/Python-colors/actions/workflows/python-app.yml/badge.svg)](https://github.com/Kajotte-studio/Python-colors/actions)
![Code Quality](https://github.com/Kajotte-studio/Python-colors/workflows/CodeQL/badge.svg)
![GitHub Actions Quality](https://img.shields.io/github/check-runs/Kajotte-studio/Python-colors/main?style=flat-square&label=quality%20check)

A professional, zero-dependency ANSI color encapsulation library for Python. Designed by **Kajotte Studio** for developers who value clean code and terminal aesthetics.

![PyPI - Version](https://img.shields.io/pypi/v/kajotte-studio-tools?color=blue&logo=pypi)
![GitHub License](https://img.shields.io/github/license/Kajotte-studio/Python-colors?color=orange)

---

## 🚀 Overview

This package provides a complete set of ANSI escape sequences for terminal text styling. It includes standard and bright variants for both foreground and background colors.

### Key Features:
- **Zero Dependencies**: Pure Python, no external bloat.
- **Full Palette**: 16 text colors and 16 background colors.
- **Progress Utilities**: Built-in `ProgressBar` for loops/batch jobs and `Timer` for countdowns.
- **Minimalist API**: Simple class-based access to ANSI codes.
- **Cross-Platform**: Enables ANSI/VT100 processing on Windows via Win32 API (`ctypes`) with no subprocess calls.

---

### 📥 Installation

You can install the package using one of the following methods:

**Method 1: Official Stable Release (Recommended)**

```bash
pip install kajotte-studio-tools
```

**Method 2: Latest Development Version (GitHub)**

```bash
pip install git+https://github.com/Kajotte-studio/Python-colors.git
```

### 🛠 Usage
Simply import the Colors class and use f-strings to style your output.
```python
from kajotte_tools import Colors
```

### Foreground colors
```python
print(f"{Colors.GREEN}Success:{Colors.RESET} Operation completed.")
print(f"{Colors.BR_CYAN}Notice:{Colors.RESET} System update available.")
```

### Background colors
```python
print(f"{Colors.BG_RED}{Colors.WHITE} CRITICAL ERROR {Colors.RESET}")
print(f"{Colors.BG_BR_YELLOW}{Colors.BLACK} WARNING {Colors.RESET} Check logs.")
```

### Alternative
```python
import kajotte_tools as kt
```
```python
print(kt.Colors.GREEN + "Clean code!" + kt.Colors.RESET)
```

### Colors Preview

Instantly visualize the full palette of 32 colors and available formatting styles in your terminal.

```python
Colors.preview()
```

### Terminal Tokens

Standardized status indicators for your console applications. No more manual formatting!

```python
from kajotte_tools import Tokens

print(f"{Tokens.SUCCESS} Operation completed!")
print(f"{Tokens.ERROR} Connection failed.")
print(f"{Tokens.INFO} System update available.")
print(f"{Tokens.WARN} Low disk space.")
```

You can preview all available tokens using:

```python
Tokens.list_tokens()
```

### Visual Progress Timer
Track your long-running tasks with a built-in progress bar and real-time countdown.

```python
from kajotte_tools import Timer

# Create a timer for a 10-second task
session = Timer("Code Optimization", 10)
session.start()
```

**Features:**
- **Dynamic Progress Bar:** Visual feedback of the task's completion.
- **Auto-formatting:** Professional headers and completion summaries.
- **Time Management:** Shows remaining time in seconds.

Perfect for background processes, data optimization, or educational sessions.

### Process Progress Bar
Track real progress in loops, file scans, and batch operations using a lightweight ANSI bar.

```python
import time
from kajotte_tools import ProgressBar

files = ["audit_1.py", "audit_2.py", "audit_3.py"]

with ProgressBar(len(files), task="Auditing files") as bar:
    for name in files:
        time.sleep(0.1)  # Your actual task here
        bar.update(1, detail=name)
```

**Features:**
- **Context Manager Support:** Works with `with` (plus manual `start()`, `update()`, and `finish()` calls).
- **Low Overhead:** Redraws are throttled to ~20 Hz so tight loops stay fast.
- **Clean Output:** Truncates long detail labels and clears trailing line characters (`\033[K`).

---

### 📝 Technical Reference

Detailed implementation details and the logic behind this class structure can be found in the technical documentation on the blog:

🔗 **[Internal Reference: index_blog_post_44_en.html](https://kajotte-studio.com/index_blog_post_44_en.html)**

---

### Documentation
- [kajotte-studio.com/docs](https://kajotte-studio.com/docs)
- [Full List](https://kajotte-studio.com/docs_list_en.html)

---

## ⚖️ License & Documentation

### License: MIT License.

- Official Website: [Kajotte-studio.com](https://Kajotte-studio.com)
- Technical Support: [Kajotte-studio.com/docs](https://Kajotte-studio.com/docs)

## 💡 Philosophy
"Simplicity is the ultimate sophistication."

Following the Kajotte Studio principle, this library provides only what is necessary, ensuring maximum performance and zero overhead for your CLI applications and bots.

---

<div align="center">
  <img src="https://img.shields.io/badge/License-MIT-black?style=flat-square" alt="MIT License" />
  <br />
  <sub>
    Developed by:
    <br>
    © Kajotte Studio
  </sub>
</div>
