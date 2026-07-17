# LeetCode Task: Valid Parentheses (`task.py`)

This file contains a coding exercise based on LeetCode Problem #20 (Valid Parentheses). It focuses on string parsing and using a list as a **Stack** data structure.

---

## Why it is used

The "Valid Parentheses" problem is a classic software engineering puzzle used to teach:
1. **The Stack Data Structure**: Stacks follow the **Last-In, First-Out (LIFO)** principle. This is the exact pattern needed to check nested configurations (like parenthesis blocks, HTML tags, or compiler syntax verification).
2. **Conditional Logic & Mapping**: Matching opening brackets to their closing equivalents using dictionaries.
3. **Data Integrity Checks**: Ensuring brackets close in the correct nested order (e.g., `{[()]}` is valid, but `[(])` is invalid).

---

## How it works (Algorithm & Logic)

The best way to solve this problem is with a **Stack**:
1. Create an empty list to act as our stack.
2. Define a dictionary mapping each closing bracket to its corresponding opening bracket:
   `mapping = {')': '(', '}': '{', ']': '['}`
3. Iterate through each character in the input string:
   - If the character is an **opening bracket** (`(`, `{`, `[`), push (append) it onto the stack.
   - If the character is a **closing bracket** (e.g., `)`):
     - Check if the stack is empty. If it is empty, there is no matching opening bracket, so the string is **invalid** (return `False`).
     - Pop the top element from the stack and verify if it matches the current closing bracket using our mapping. If they don't match, the string is **invalid** (return `False`).
4. After checking all characters, check the stack:
   - If the stack is empty, all opening brackets were successfully matched and closed. Return `True`.
   - If the stack is not empty, some opening brackets were left unclosed. Return `False`.

```mermaid
graph TD
    Start([Input String]) --> Loop[Get next character]
    Loop -->|Is Opening Bracket| Push[Push onto Stack] --> Loop
    Loop -->|Is Closing Bracket| CheckStack{Is Stack Empty?}
    CheckStack -->|Yes| Invalid([Return False])
    CheckStack -->|No| Pop[Pop Top of Stack]
    Pop --> Match{Does it match the bracket type?}
    Match -->|No| Invalid
    Match -->|Yes| Loop
    Loop -->|End of String| FinalCheck{Is Stack Empty?}
    FinalCheck -->|Yes| Valid([Return True])
    FinalCheck -->|No| Invalid
```

---

## Code Reference & Solution

Here is a complete, well-documented implementation to solve the task in `task.py`:

```python
def is_valid_parentheses(s: str) -> bool:
    stack = []
    
    mapping = {")": "(", "}": "{", "]": "["}
    
    for char in s:
        if char in mapping:
            top_element = stack.pop() if stack else '#'
            
            if mapping[char] != top_element:
                return False
        else:
            stack.append(char)
            
    return len(stack) == 0

if __name__ == "__main__":
    user_input = input("Enter bracket string (e.g. {[()]}): ").strip()
    result = is_valid_parentheses(user_input)
    print(f"Is valid: {result}")
```

### Detailed Explanation
- `def is_valid_parentheses(s: str) -> bool:`: Defines the function taking a string `s` and returning a boolean.
- `stack = []`: Initializes an empty list `stack` to be used as a Last-In-First-Out (LIFO) stack.
- `mapping = {")": "(", "}": "{", "]": "["}`: Maps each closing bracket key to its matching opening bracket value.
- `for char in s:`: Iterates through each character `char` in the input string `s`.
- `if char in mapping:`: Checks if the character is a closing bracket (since only closing brackets are keys in `mapping`).
- `top_element = stack.pop() if stack else '#'`: Pops the top opening bracket off the stack if the stack is not empty; otherwise, assigns a dummy value `'#'`.
- `if mapping[char] != top_element:`: Compares the expected opening bracket against the actual popped bracket. If they don't match, returns `False` immediately.
- `else: stack.append(char)`: If the character is an opening bracket, pushes it onto the stack.
- `return len(stack) == 0`: If the stack is empty after iterating, returns `True` (all brackets matched); otherwise, returns `False`.
- `user_input = input(...).strip()`: Takes string input from the user and strips whitespace.
- `result = is_valid_parentheses(user_input)`: Runs the validation function.
- `print(f"Is valid: {result}")`: Displays the boolean result to the console.

---

## Complexity Analysis

- **Time Complexity**: $\mathcal{O}(N)$ where $N$ is the length of the string. We iterate through the string exactly once, performing constant time $\mathcal{O}(1)$ push and pop operations on the stack.
- **Space Complexity**: $\mathcal{O}(N)$ in the worst case (e.g., if the string contains only opening brackets like `((((((`, the stack will store all of them).

