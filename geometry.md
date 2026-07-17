# Python Packages: The Geometry Package (`geometry/`)

The `geometry` folder is a Python **package** containing several arithmetic modules. It demonstrates how to group related modules together under a common namespace to construct large, structured codebases.

---

## Why it is used

In Python, as a project grows, putting all files in the root folder becomes disorganized.
1. **Hierarchical Organization**: A Package allows you to structure files into folders (e.g., grouping database code, math utilities, or UI assets separately).
2. **Namespace Partitioning**: It prevents submodules in different packages from conflicting with each other even if they share function names (e.g., `geometry.add_sub.add` vs `database.crud.add`).
3. **API Exposing**: Enables packaging code neatly for distribution or clean library imports.

---

## How Packages Work in Python

### 1. Package Structure
A directory is recognized as a Python package if it contains an initialization file named `__init__.py`. In this repository, the package layout is:
```text
python_learning/
│
└── geometry/
    ├── __init__.py      # Package initialization file (empty)
    ├── add_sub.py       # Module for addition and subtraction
    ├── devide.py        # Module for division with error checking
    └── multi.py         # Module for multiplication
```

### 2. The Role of `__init__.py`
- Historically (Python 2 and early Python 3), a package **must** contain an `__init__.py` file to be recognized by Python.
- In Python 3.3+, directory packages can exist without it (called *Namespace Packages*), but keeping an `__init__.py` file remains a best practice.
- `__init__.py` is executed when the package is imported. You can use it to perform package-level setup, define package constants, or customize what functions get exposed when a user writes `from geometry import *`.

---

## Code Reference & Implementation

Here are the code files that compose the `geometry` package:

### 1. `geometry/__init__.py`
This file is currently empty, indicating a standard package namespace initialization.
```python
```

### 2. `geometry/add_sub.py`
Exposes addition and subtraction utilities:
```python
def add(x, y):
    return x + y

def sub(x, y):
    return x - y
```

### Detailed Explanation
- `def add(x, y):`: Defines function `add` to compute the sum of two inputs.
- `def sub(x, y):`: Defines function `sub` to subtract the second input from the first.

### 3. `geometry/devide.py`
Exposes division utility with error checking:
```python
def div(x, y):
    if y == 0:
        raise ValueError("cannot divide by zero")
    return x / y
```

### Detailed Explanation
- `if y == 0:`: Checks if divisor `y` is zero.
- `raise ValueError(...)`: Halts and throws a value error to prevent division by zero.
- `return x / y`: Returns the division result as a float.

### 4. `geometry/multi.py`
Exposes multiplication utility:
```python
def mul(x, y):
    return x * y
```

### Detailed Explanation
- `def mul(x, y):`: Defines function `mul` to compute the product of two inputs.

---

## How to Import from a Package

You can import and use modules inside a package in different ways from a script outside the package directory (e.g., from the root `main.py`):

### Option A: Import individual submodules
```python
import geometry.add_sub
import geometry.devide

print(geometry.add_sub.add(5, 3))
print(geometry.devide.div(10, 2))
```

### Detailed Explanation
- `import geometry.add_sub`: Imports the `add_sub` module from inside the `geometry` package.
- `geometry.add_sub.add(5, 3)`: Invokes the `add` function by writing the full package-module path prefix.

### Option B: Import functions directly (Recommended for clean syntax)
```python
from geometry.add_sub import add, sub
from geometry.multi import mul
from geometry.devide import div

print(add(10, 20))
print(mul(4, 5))
```

### Detailed Explanation
- `from geometry.add_sub import add, sub`: Directly binds functions `add` and `sub` from the submodule into the calling script's namespace.
- `add(10, 20)`: Calls `add` directly without any prefix.

### Option C: Expose APIs directly in `__init__.py`
If you edit `geometry/__init__.py` to import functions:
```python
from .add_sub import add, sub
from .multi import mul
from .devide import div
```
Then, you can import them directly from the package name:
```python
from geometry import add, mul

print(add(2, 3))
```

### Detailed Explanation
- `from .add_sub import add, sub` (inside `__init__.py`): Uses relative path `.` (current folder) to load `add` and `sub` into the package's root namespace.
- `from geometry import add`: Allows user to import functions directly from the package name, shortening the import syntax.

