# Python Learning Repository: Basic to Advanced

Welcome to your Python learning workspace! This repository contains a structured, hands-on path to mastering Python, ranging from core syntax basics to advanced Object-Oriented Programming (OOP) and real-world system automation projects.

Each file and folder in this repository has been comprehensively documented with its own explanation guide.

---

## 🗺️ Learning Roadmap & File Directory

Below is the index of all files and folders available in this workspace. Click on the corresponding documentation link to view why and how each file is used, complete with clean code references.

| File / Folder | Documentation Link | Difficulty | Description & Core Concepts Covered |
| :--- | :--- | :--- | :--- |
| 📄 `main.py` | [main.md](file:///C:/Users/ripan/Documents/python_learning/main.md) | 🟢 **Basic to Advanced** | Core Python Reference Manual (72+ topics including loops, regex, data structures, generators, decorators, file I/O, OOP, and operator overloading). |
| 📄 `math_utils.py` | [math_utils.md](file:///C:/Users/ripan/Documents/python_learning/math_utils.md) | 🟡 **Intermediate** | Modular programming, custom helper libraries, standard math functions, and the `if __name__ == "__main__"` execution block. |
| 📁 `geometry/` | [geometry.md](file:///C:/Users/ripan/Documents/python_learning/geometry.md) | 🟡 **Intermediate** | Creating packages, `__init__.py` module initialization, namespace management, and nested directory imports. |
| 📄 `task.py` | [task.md](file:///C:/Users/ripan/Documents/python_learning/task.md) | 🟡 **Intermediate** | Valid Parentheses Stack Challenge (LeetCode #20 variation). Focuses on stack data structures, mappings, and edge-case testing. |
| 📁 `new/` | [new.md](file:///C:/Users/ripan/Documents/python_learning/new.md) | 🟢 **Basic** | Directory hierarchy traversal, reading nested text files, relative vs absolute pathing, and using `pathlib` for safety. |

## 📂 New Module Overview

The **`new/`** directory demonstrates how to work with nested directories and file paths in Python. It includes a `new.md` guide that explains:

- Why separating data files from code is important.
- The difference between relative and absolute paths.
- Using the modern `pathlib` library for cross‑platform path handling.
- A practical script that reads a text file located at `new/subnew/file.txt` and prints its contents.
- A detailed line‑by‑line explanation of each statement in the script.

### How to Run the Example

```bash
python new/new_script.py  # if you create the script based on the guide
```

Make sure you are in the repository root when executing the command so that the relative path `new/subnew/file.txt` resolves correctly.

---

## 🚀 How to Run the Files

### 1. General Setup
Ensure you have Python installed. You can install all library requirements using the provided `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### 2. Running the Utilities
You can test the modular utility scripts directly in your terminal:
```bash
python math_utils.py
```

