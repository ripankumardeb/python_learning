# File Systems: Nested Directories and File Paths (`new/`)

The `new` directory layout contains a nested structure: `new/subnew/file.txt`. It demonstrates how Python scripts navigate nested directory trees, read files from subdirectories, and handle cross-platform pathing.

---

## Why it is used

In software systems, data is rarely stored in the same folder as execution scripts.
1. **Separation of Assets**: Keeps data files, logs, configurations, and scripts organized in separate directories.
2. **Path Resolution Practice**: Crucial for learning how to load files dynamically without hardcoding absolute paths (which break when the codebase is moved to a different machine).

---

## How Directory Paths Work in Python

### 1. Relative vs. Absolute Paths
- **Absolute Path**: The full system path from the root drive, e.g., `C:\Users\ripan\Documents\python_learning\new\subnew\file.txt`.
- **Relative Path**: The path relative to the current working directory of the running script, e.g., `new/subnew/file.txt`.

> [!WARNING]
> Relative paths resolve relative to where you **run** the script from in the terminal, not where the script is located. This is a common source of bugs.

### 2. Using `pathlib` for Dynamic Path Resolution
The modern and recommended way to locate files relative to the current script file is using Python's built-in `pathlib` library:
- `Path(__file__)` gets the path of the current script.
- `.parent` gets its directory.
- `/` is overloaded to join paths in a cross-platform way (works on both Windows and Linux/macOS).

---

## Code Reference & Implementation

### 1. File Structure
The file structure inside the folder is:
- `C:\Users\ripan\Documents\python_learning\new\subnew\file.txt`
Content:
```text
this is myfile.txt
```

### 2. Python Script to Read the File Dynamically
Here is how you can read the nested text file dynamically in Python:

```python
from pathlib import Path

script_dir = Path(__file__).resolve().parent

file_path = script_dir / "new" / "subnew" / "file.txt"

print(f"Resolving file path: {file_path}")

try:
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()
        print("\n--- File Content ---")
        print(content)
        print("--------------------")
except FileNotFoundError:
    print(f"Error: The file at {file_path} was not found.")
```

### Detailed Explanation
- `from pathlib import Path`: Imports the `Path` class from Python's standard `pathlib` library to handle object-oriented filesystem paths.
- `script_dir = Path(__file__).resolve().parent`: 
  - `__file__` gets the path of the current Python script.
  - `.resolve()` evaluates any symlinks and absolute paths to return the full canonical path.
  - `.parent` navigates up one level, resolving to the script's enclosing directory.
- `file_path = script_dir / "new" / "subnew" / "file.txt"`: Uses the overloaded slash (`/`) operator in `Path` to construct a cross-platform path to the target text file.
- `print(f"Resolving file path: {file_path}")`: Displays the resolved path to verify the file location.
- `try:`: Initiates a try-except block to gracefully handle file access issues.
- `with open(file_path, "r", encoding="utf-8") as file:`: Opens the file in read-only (`"r"`) mode with UTF-8 encoding. The `with` context manager guarantees the file closes automatically when leaving the block.
- `content = file.read()`: Reads the entire file content into string variable `content`.
- `except FileNotFoundError:`: Catches the specific `FileNotFoundError` if the file doesn't exist at the resolved path, avoiding a program crash.

