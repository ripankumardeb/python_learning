# Mathematics Utilities Module (`math_utils.py`)

The `math_utils.py` file is a custom helper module containing basic arithmetic functions. It demonstrates key concepts in modular programming, error handling, and python script execution entry points.

---

## Why it is used

In software development, writing all code inside a single file makes it unmaintainable and difficult to test. 
1. **Code Reusability**: By wrapping helper logic in functions within a separate module (`math_utils.py`), other files (like `main.py`) can import and use them without rewriting code.
2. **Namespace Management**: Helps keep the main application clean and avoids variable name collisions.
3. **Standalone Testing**: Provides a way to run tests on utilities independently.

---

## How it works (Core Concepts)

### 1. Function Definitions
Functions are declared using the `def` keyword. They take input arguments, perform calculations, and return results.
```python
def add(x, y):
    return x + y
```

### 2. Error Handling (Division by Zero)
The `div(x, y)` function performs division. Dividing a number by zero is mathematically undefined and throws a `ZeroDivisionError` in Python. To handle this explicitly, we check if the divisor `y` is `0` and raise a custom `ValueError` with a descriptive message:
```python
def div(x, y):
    if y == 0:
        raise ValueError("cannot divide by zero")
    return x / y
```

### 3. The `__name__ == "__main__"` Entry Point
When a Python file is run, Python automatically assigns a special variable called `__name__` to the string `"__main__"`. 
However, if this file is **imported** into another script (e.g., `import math_utils` in `main.py`), Python assigns `__name__` to the filename `"math_utils"`.

By wrapping test code inside an `if __name__ == "__main__":` block:
- The test code runs if we run `python math_utils.py` directly.
- The test code **does not run** if `math_utils.py` is imported into another file, keeping imports clean and preventing side effects.

```python
if __name__ == "__main__":
    print("after main i write")
    hello()
```

---

## Code Reference

Here is the complete code in `math_utils.py`:

```python
def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y == 0:
        raise ValueError("cannot divide by zero")
    return x / y

def hello():
    print("hello print hoya")

if __name__ == "__main__":
    print("after main i write")
    hello()
```

### Detailed Explanation
- `def add(x, y):`: Defines a function named `add` that accepts parameters `x` and `y`.
- `return x + y`: Computes the sum of `x` and `y` and returns the result.
- `def sub(x, y):`: Defines a function named `sub` that accepts parameters `x` and `y`.
- `return x - y`: Computes the subtraction of `y` from `x` and returns the result.
- `def mul(x, y):`: Defines a function named `mul` that accepts parameters `x` and `y`.
- `return x * y`: Computes the product of `x` and `y` and returns the result.
- `def div(x, y):`: Defines a function named `div` that accepts parameters `x` and `y`.
- `if y == 0:`: Checks if the divisor `y` is zero.
- `raise ValueError("cannot divide by zero")`: Raises a `ValueError` exception with a descriptive error message to halt execution if `y` is zero.
- `return x / y`: Divides `x` by `y` and returns the floating-point result.
- `def hello():`: Defines a function named `hello` which takes no arguments.
- `print("hello print hoya")`: Prints a custom greeting to the console.
- `if __name__ == "__main__":`: The standard check that determines if the file is running directly as a script.
- `hello()`: Calls the `hello()` function inside the execution block.

---

## How to Import in other scripts

To use these functions in another python file located in the same directory:
```python
import math_utils

result_add = math_utils.add(10, 5)
print(result_add)

from math_utils import div

try:
    print(div(10, 0))
except ValueError as e:
    print(f"Error: {e}")
```

### Detailed Explanation
- `import math_utils`: Imports the entire `math_utils` module namespace.
- `math_utils.add(10, 5)`: Calls the `add` function from the imported module using the module prefix.
- `from math_utils import div`: Imports only the `div` function directly into the local namespace.
- `try:`: Starts a try-except block to safely attempt code that may raise an error.
- `print(div(10, 0))`: Calls the `div` function with arguments that trigger the zero-division check, raising a `ValueError`.
- `except ValueError as e:`: Catches the raised `ValueError` and stores the exception object in variable `e`.
- `print(f"Error: {e}")`: Prints a formatted string containing the text of the exception message.

