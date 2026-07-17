# Python Learning Reference Manual: Basic to Advanced

Welcome to the comprehensive Python Learning Reference Manual. This document contains a structured, step-by-step walkthrough of Python programming concepts, complete with descriptions of **Why** they are used, **How** they work, and **Interactive Code Examples** based on the repository's `main.py` script.

## Table of Contents 

- [1. PRINTING AND VARIABLES](#1-printing-and-variables)
- [2. INPUT AND FORMATTING](#2-input-and-formatting)
- [3. LOGICAL OPERATORS (and, or, not)](#3-logical-operators-and-or-not)
- [4. BITWISE OPERATORS (&, |, ^, <<, >>)](#4-bitwise-operators-|-^-<<->>)
- [5. IDENTITY OPERATORS (is, is not)](#5-identity-operators-is-is-not)
- [6. MEMBERSHIP OPERATORS (in, not in)](#6-membership-operators-in-not-in)
- [7. LOOP (for, while, do-while)](#7-loop-for-while-do-while)
- [8. PASS KEYWORD](#8-pass-keyword)
- [9. STRING FUNCTIONALITY](#9-string-functionality)
- [10. ESCAPE SEQUENCES](#10-escape-sequences)
- [11. REGULAR EXPRESSIONS (re module)](#11-regular-expressions-re-module)
- [12. LIST OPERATIONS](#12-list-operations)
- [13. LIST MODIFICATION](#13-list-modification)
- [14. SHALLOW COPY & DEEP COPY](#14-shallow-copy-deep-copy)
- [15. ZIP AND ENUMERATE](#15-zip-and-enumerate)
- [16. LIST COMPREHENSION](#16-list-comprehension)
- [17. SORT & SORTED](#17-sort-sorted)
- [18. TUPLES](#18-tuples)
- [19. PACKING & UNPACKING](#19-packing-unpacking)
- [20. TUPLE METHODS & FUNCTIONS](#20-tuple-methods-functions)
- [21. SETS THEORY](#21-sets-theory)
- [22. SETS METHODS & FUNCTIONS & OPERATORS](#22-sets-methods-functions-operators)
- [23. SET COMPREHENSTION](#23-set-comprehenstion)
- [24. FROZEN SETS](#24-frozen-sets)
- [25. DICTIONARY THEORY](#25-dictionary-theory)
- [26. DICTIONARY METHODS](#26-dictionary-methods)
- [27. DICTIONARY FUNCTIONS](#27-dictionary-functions)
- [28. NESTED DICTIONARY](#28-nested-dictionary)
- [29. DICTIONARY COMPREHENSION](#29-dictionary-comprehension)
- [30. FUNCTION](#30-function)
- [31. FUNCTION ARGUMENTS TYPES](#31-function-arguments-types)
- [32. SCOPE OF FUNCTION](#32-scope-of-function)
- [33. GLOBAL & NONLOCAL KEYWORD](#33-global-nonlocal-keyword)
- [34. LEGB RULE (local, enclosing, global, built-in)](#34-legb-rule-local-enclosing-global-built-in)
- [35. FUNCTION ARE 1ST CLASS CITIZEN](#35-function-are-1st-class-citizen)
- [36. LAMBDA FUNCTION (ANONYMOLUS FUNCTION)](#36-lambda-function-anonymolus-function)
- [37. MAP](#37-map)
- [38. FILTER](#38-filter)
- [39. REDUCE](#39-reduce)
- [40. ITERATOR & ITERABLE](#40-iterator-iterable)
- [41. CUSTOM FOR LOOP](#41-custom-for-loop)
- [42. CUSTOM RANGE FUNCTION](#42-custom-range-function)
- [43. GENERATORs FUNCTION](#43-generators-function)
- [44. RETURN V/S YIELD](#44-return-v-s-yield)
- [45. DECORATORS FUNCTIONS](#45-decorators-functions)
- [46. EXCEPTION HANDELING](#46-exception-handeling)
- [47. RAISE KEYWORD](#47-raise-keyword)
- [48. CUSTOM EXCEPTION](#48-custom-exception)
- [49. EXCEPTION CHANING](#49-exception-chaning)
- [50. PRINT VS LOGGIN](#50-print-vs-loggin)
- [51. FILE HANDLING](#51-file-handling)
- [51. FILE HANDLING CONTEXT MANAGER](#51-file-handling-context-manager)
- [52. HANDLING CSV & JSON FILE](#52-handling-csv-json-file)
- [53. PICKLING & UNPICKLING](#53-pickling-unpickling)
- [54. OS & PATHLIB MODULE METHODS](#54-os-pathlib-module-methods)
- [55. FILE PERMISSION](#55-file-permission)
- [56. MODULE, PACKAGE, & LIBRARY](#56-module-package-library)
- [58. CREATING OWN MODULES & PACKAGES](#58-creating-own-modules-packages)
- [59. CLASS, OBJECT, INIT & CONSTRUCTOR](#59-class-object-init-constructor)
- [60. PARAMETERISED & NON-PARAMETERISED CONSTRUCTOR](#60-parameterised-non-parameterised-constructor)
- [61. INSTANCe & CLASS ATTRIBUTE](#61-instance-class-attribute)
- [61. INSTANCE, CLASS, STATIC METHODS](#61-instance-class-static-methods)
- [61. ENCAPSULATION PRIVATE & PROTECT](#61-encapsulation-private-protect)
- [62. GETTER & SETTER METHODS](#62-getter-setter-methods)
- [62. PROPERTY DECORATOR](#62-property-decorator)
- [63. SINGLE INHERITANCE](#63-single-inheritance)
- [64. MULTIPLE INHERITANCE](#64-multiple-inheritance)
- [65. MULTILEVEL INHERITANCE](#65-multilevel-inheritance)
- [66. HIERARCHICAL INHERITANCE](#66-hierarchical-inheritance)
- [67. METHOD OVERRIDING](#67-method-overriding)
- [68. SUPER KEYWORD](#68-super-keyword)
- [69. POLYMORPHISM](#69-polymorphism)
- [70. ABSTRUCT METHODS AND CLASS](#70-abstruct-methods-and-class)
- [71. DUNDER METHOD & MAGIC METHOD](#71-dunder-method-magic-method)
- [72. OPERATOR OVERLOADING](#72-operator-overloading)

---

## 1. PRINTING AND VARIABLES

### Why it is used
To print output to the console and store data in memory using variables.

### How to use it
Use the `print()` function with optional arguments like `sep` (separator) and `end` (ending character). Define variables using the assignment operator `=` and check their types using the `type()` function.

### Code Example
```python
a = 5
b = print("hello" , 4, 'a', True, sep="~", end="!" )
print(type(a))
```

### Detailed Explanation
- `a = 5`: Creates a variable named `a` and assigns it the integer value `5`.
- `b = print(...)`: Calls `print()` with multiple arguments. The outputs are printed, and the return value (`None`) is assigned to `b`.
- `sep="~"`: Overrides the default separator (space) with a tilde.
- `end="!"`: Overrides the default newline character with an exclamation mark, so subsequent prints continue on the same line.
- `type(a)`: Evaluates the datatype of variable `a`, which is `<class 'int'>`.

---

## 2. INPUT AND FORMATTING

### Why it is used
To take input from the user at runtime and format output strings to display messages dynamically.

### How to use it
Use the `input()` function to prompt the user. You can chain `.split()` to take multiple inputs in a single line. Use `.format()` or f-strings (`f"...{var}..."`) for clean string formatting and interpolation.

### Code Example
```python
a,b= input("enter numbers : ").split(",")
print(a,b)
print(int(a),int(b))

name = input("enter your name : ")
age = input("enter your age : ")
print("hello, my name is {}, I am {} years old".format(name,age))
print(f"hello, my name is {name}, I am {age} years old")
```

### Detailed Explanation
- `input("...")`: Suspends program execution to accept user keyboard input as a string.
- `.split(",")`: Splits the input string at each comma, returning a list of strings.
- `a, b = input(...).split(...)`: Performs tuple unpacking, assigning the split values to variables `a` and `b`.
- `int(a)`: Typecasts/converts the string variable `a` to an integer.
- `.format(name, age)`: Replaces curly braces `{}` in a string with the corresponding values of `name` and `age`.
- `f"... {name} ..."`: An f-string (formatted string literal) that directly interpolates variables inside curly braces.

---

## 3. LOGICAL OPERATORS (and, or, not)

### Why it is used
To combine multiple boolean expressions and evaluate conditional blocks.

### How to use it
Use `and` (both conditions must be true), `or` (at least one condition must be true), and `not` (reverses the boolean state of the expression) within `if-else` control flow blocks.

### Code Example
```python
a = 10
b = 20
if a<20 or not b>19:
    print("true")
else:
    print("false")
```

### Detailed Explanation
- `a = 10`, `b = 20`: Initial variable assignments.
- `if a < 20 or not b > 19:`: Evaluates the conditions. `a < 20` is `True`. `b > 19` is `True`, so `not b > 19` is `False`. The `or` combines `True` and `False` to evaluate to `True`.
- `else:`: Specifies the fallback block of code to run if the condition evaluates to `False`.

---

## 4. BITWISE OPERATORS (&, |, ^, <<, >>)

### Why it is used
To perform direct operations on the binary representation of integers, commonly used in systems programming and flag management.

### How to use it
Use `&` (AND), `|` (OR), `^` (XOR), `~` (NOT), `<<` (Left shift - multiplies by powers of 2), and `>>` (Right shift - divides by powers of 2).

### Code Example
```python
Bitwise Operators Demonstration
5 in binary is 0101
3 in binary is 0011

a = 5
b = 3
print(f"a ({a}) in binary: {bin(a)}")
print(f"b ({b}) in binary: {bin(b)}")
print(f"a & b (AND): {a & b}")
print(f"a | b (OR):  {a | b}")
print(f"a ^ b (XOR): {a ^ b}")
print(f"a << 1 (LShift): {a << 1}")
print(f"a >> 1 (RShift): {a >> 1}")
```

### Detailed Explanation
- `bin(a)`: Returns the binary representation of integer `a` prefixed with `0b`.
- `a & b`: Performs a bitwise AND on each bit (returns 1 only if both bits are 1).
- `a | b`: Performs a bitwise OR on each bit (returns 1 if at least one bit is 1).
- `a ^ b`: Performs a bitwise XOR (returns 1 if bits are different).
- `a << 1`: Shifts bits left by 1 position, effectively multiplying the number by 2.
- `a >> 1`: Shifts bits right by 1 position, effectively dividing the number by 2 (floor division).

---

## 5. IDENTITY OPERATORS (is, is not)

### Why it is used
To check if two variables point to the exact same memory address (reference equality), which is different from value equality (`==`).

### How to use it
Use the `is` and `is not` operators. Mutable objects like lists created independently will have different memory addresses, so `is` returns `False` even if their values are identical.

### Code Example
```python
a= "something"
b= "something"
print(a is b)
print(a is not b)

a= [1,2,3]
b= [1,2,3]
print(a is b)
print(a is not b)
```

### Detailed Explanation
- `a = "something"`, `b = "something"`: Strings are immutable. Python optimizes memory by pointing both to the same object (string interning).
- `a is b`: Evaluates to `True` because strings `a` and `b` reference the same memory address.
- `a = [1, 2, 3]`, `b = [1, 2, 3]`: Lists are mutable, so Python allocates separate memory blocks for each list.
- `a is b`: Evaluates to `False` because the lists reside at different memory addresses, even though they contain the same values.

---

## 6. MEMBERSHIP OPERATORS (in, not in)

### Why it is used
To determine whether a specific item or sequence exists within a collection (like a string, list, tuple, or set).

### How to use it
Use the `in` and `not in` operators. They return a boolean value based on whether the search term is found in the target collection.

### Code Example
```python
a= "something"
print("r" in a)
print("r" not in a)
```

### Detailed Explanation
- `a = "something"`: Defines a target string.
- `"r" in a`: Searches string `a` for character `"r"`. Returns `False`.
- `"r" not in a`: Evaluates to `True` because 'r' is indeed absent from the string 'something'.

---

## 7. LOOP (for, while, do-while)

### Why it is used
To execute a block of code repeatedly a set number of times or as long as a certain condition remains true.

### How to use it
Use the `for` loop to iterate over a sequence (such as a list, string, or `range()`). Use a `while` loop to repeat code as long as its condition evaluates to `True`. Python does not have a native `do-while` loop, but it can be simulated using `while True:` and `break`.

### Code Example
```python
for i in range(1,11,2):
    print(i)

x=1
while x<11:
    print(x)
    x+=1
```

### Detailed Explanation
- `range(1, 11, 2)`: Generates numbers starting at `1`, ending before `11`, stepping by `2` (i.e., `1, 3, 5, 7, 9`).
- `for i in range(...)`: Loops through each generated value, assigning it to `i` on each iteration.
- `while x < 11:`: Keeps looping as long as the variable `x` is less than `11`.
- `x += 1`: Increments `x` by 1 inside the while loop to eventually terminate the loop.

---

## 8. PASS KEYWORD

### Why it is used
To act as a syntactical placeholder in empty code blocks (such as empty functions, classes, or loops) where Python expects an indented statement.

### How to use it
Write the keyword `pass` in any empty block. It executes as a null operation and prevents code formatting/syntax errors.

### Code Example
```python
if 1==1:
    pass
```

### Detailed Explanation
- `if 1 == 1:`: A conditional statement that evaluates to `True`.
- `pass`: Serves as a placeholder. Without `pass`, Python would raise an `IndentationError` since the `if` block is empty.

---

## 9. STRING FUNCTIONALITY

### Why it is used
To clean, analyze, transform, search, and parse text data.

### How to use it
Call built-in string methods on string objects, such as `.strip()` (removes whitespace), `.replace(old, new)`, `.find(sub)` / `.index(sub)` (finds index), `.count(sub)` (counts occurrences), `.upper()`, `.lower()`, `.capitalize()`, `.title()`, and `len()` to get length.

### Code Example
```python
value = "something"
str = "   hello world world {}   "
print(str.strip())
print(str.lstrip())
print(str.rstrip())

print(str.replace("hello","world"))
print(str.find("hello"))
print(str.rfind("world"))
print(str.index("world"))
print(str.rindex("world"))
print(str.format(value))
print(len(str))
print(str.count("world"))
print(str.upper())
print(str.lower())
print(str.capitalize())
print(str.title())
```

### Detailed Explanation
- `.strip()`: Removes leading and trailing whitespace from the string.
- `.lstrip()`: Removes only leading (left-side) whitespace.
- `.rstrip()`: Removes only trailing (right-side) whitespace.
- `.replace("hello", "world")`: Replaces all occurrences of "hello" with "world".
- `.find("hello")`: Returns the index of the first occurrence of "hello" (returns `-1` if not found).
- `.rfind("world")`: Returns the index of the last (rightmost) occurrence of "world".
- `.index("world")`: Similar to `.find()`, but raises a `ValueError` if the substring is not found.
- `.rindex("world")`: Similar to `.rfind()`, but raises a `ValueError` if not found.
- `.upper()`, `.lower()`: Converts the entire string to uppercase or lowercase.
- `.capitalize()`: Capitalizes the very first character of the string.
- `.title()`: Capitalizes the first letter of each word in the string.

---

## 10. ESCAPE SEQUENCES

### Why it is used
To represent special characters (like newlines, tabs, and backslashes) inside string literals without breaking string syntax.

### How to use it
Prefix special characters with a backslash: `\n` (newline), `\t` (horizontal tab), `\\` (literal backslash), `\"` (literal double quote), `\b` (backspace), and `\r` (carriage return).

### Code Example
```python
print("my name\n is ripan")
print("my name\t is ripan")
print("my name\\ is ripan\\")
print("my name \"is ripan\"")
print("my name is\r ripan ")
print("my name is\b ripan ")
print("my name is \f ripan ")
```

### Detailed Explanation
- `\n`: Moves the print cursor to the next line (Newline).
- `\t`: Inserts a horizontal tab space.
- `\\`: Prints a single literal backslash.
- `\"`: Prints a literal double quote inside a double-quoted string.
- `\r`: Carriage return. Moves the print cursor back to the beginning of the current line, causing subsequent text to overwrite previous text.
- `\b`: Backspace. Removes the preceding character.

---

## 11. REGULAR EXPRESSIONS (re module)

### Why it is used
To perform complex string matching, validation, extraction, and search operations using search patterns.

### How to use it
Import the `re` module. Use `re.match()` to match at the beginning, `re.search()` to find the first occurrence anywhere, `re.findall()` to extract all matches, `re.finditer()` to get an iterator of match objects, `re.sub()` to replace matches, and `re.split()` to divide strings based on a pattern. Check basic character categories with `.isalpha()`, `.isdigit()`, and `.isalnum()`.

### Code Example
```python
import re
pattern = r"\d+"
a = "1234abc456"
match = re.match(pattern,a)
print(match.group())

import re
pattern = r"\d+"
a = "abc1234"
search = re.search(pattern,a)
print(search.group())

import re
pattern = r"\d+"
a = "1234abc456"
findall = re.findall(pattern,a)
print(findall)

import re
pattern = r"\d+"
a = "1234abc456"
match = re.finditer(pattern,a)
for i in match:
    print(i.group() , i.span())

import re
pattern = r"\d+"
a = "1234abc456"
new = re.sub(pattern, "X", a)
print(new)

import re
pattern = r"\d+"
a = "1234abc456"
splits = re.split(pattern,a)
print(splits)

import re
text = "please contect us at support@gmail.com or test12@gmail.com or ripan12@gmail.com"
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
email_address = re.findall(pattern,text)
print(email_address)

import re
number = "12-23-344 this is my number"
result = re.sub(r"\d","*",number)
print(result)

import re
text = "apple,banana;orange:grape"
splits = re.split(",|;|:" , text)
print(splits)

s1 = "hello"
s2 = "12345"
s3 = "hello123"
print(s1.isalpha())
print(s2.isdigit())
print(s3.isalnum())
```

### Detailed Explanation
- `re.match(pattern, string)`: Evaluates if the pattern matches at the absolute start of the string.
- `.group()`: Retrieves the matched text from the match object.
- `re.search(pattern, string)`: Scans the entire string to find the first position where the pattern matches.
- `re.findall(pattern, string)`: Finds all non-overlapping matches and returns them as a list of strings.
- `re.finditer(pattern, string)`: Returns an iterator yielding match objects for all matches, allowing access to match spans.
- `.span()`: Returns a tuple `(start, end)` index positions of the match in the string.
- `re.sub(pattern, replacement, string)`: Replaces occurrences of the pattern with the replacement string.
- `re.split(pattern, string)`: Splits the string into a list using the pattern matches as split boundaries.
- `.isalpha()`, `.isdigit()`, `.isalnum()`: String state queries returning True if string consists strictly of letters, digits, or alphanumeric characters.

---

## 12. LIST OPERATIONS

### Why it is used
To store ordered, indexable, and mutable sequences of elements, potentially of mixed data types.

### How to use it
Create lists using square brackets `[]` or the `list()` constructor. Access elements using zero-based indexing and slicing (`list[start:end:step]`). Slicing supports negative steps to reverse or backtrack.

### Code Example
```python
b = [1,"2",[1,2,3],3+3, True, [2,'e',5,3]]
print(type(b))
print(b[3])
print(b[0:3])
print(b[4::-2])
print(b[::])
print(b[::2])
print(b[0:5:2])
print(b[5][1::-1])
print(b[5][1:3])

l1 = [1, 2, 3]
l2 = [4, 5, 6,2,1]
l3 = l1+l2
print(list(reversed(l3)))
```

### Detailed Explanation
- `b = [1, "2", [1,2,3], 3+3, True, [2,'e',5,3]]`: Declares a list with elements of varying types, including an expression (`3+3`) and nested lists.
- `b[3]`: Accesses the element at index 3 (evaluates to `6`).
- `b[0:3]`: Slices elements from index 0 up to (but excluding) 3.
- `b[4::-2]`: Slices backwards starting at index 4, stepping backwards by 2.
- `b[::]`: Returns a complete shallow copy of the list.
- `b[5][1::-1]`: Accesses the nested list at index 5 and slices it backwards starting at index 1.
- `l1 + l2`: Concatenates two lists into a single new list.
- `l1 * 3`: Repeats the elements of list `l1` three times.
- `max()`, `min()`, `sum()`: Returns the maximum, minimum, or sum of numeric elements in the list.
- `sorted(l)`: Returns a new sorted list of elements.
- `list(reversed(l))`: Reverses the elements and outputs them as a list.

---

## 13. LIST MODIFICATION

### Why it is used
To add, insert, remove, copy, or clear elements in an existing list.

### How to use it
Use `.append(x)` (add to end), `.extend(iterable)` (add multiple to end), `.insert(i, x)` (insert at index), `.remove(x)` (remove first match), `.pop(i)` (remove and return item at index), `.copy()` (shallow copy), and `.clear()` (remove all items). Use `del list_name` to delete the list variable.

### Code Example
```python
l = [1, 2, 3,4 ,5,6,7,8]
l.append(10)
l.extend([11,12])
l.insert(2,2.5)
l.remove(1)
l.pop()
l.pop(2)
r = l.copy()
l.clear()
del l
print(l)
```

### Detailed Explanation
- `.append(10)`: Adds the integer `10` as a single element to the end of the list.
- `.extend([11, 12])`: Appends all elements of the provided list `[11, 12]` to the end of the list.
- `.insert(2, 2.5)`: Inserts the value `2.5` at index `2`, shifting all subsequent elements to the right.
- `.remove(1)`: Searches for and deletes the first occurrence of value `1` (raises `ValueError` if not found).
- `.pop()`: Deletes and returns the last element of the list.
- `.pop(2)`: Deletes and returns the element at index `2`.
- `.copy()`: Returns a shallow copy of the list.
- `.clear()`: Removes all elements, leaving the list empty.
- `del l`: Deletes the list reference variable from memory entirely.

---

## 14. SHALLOW COPY & DEEP COPY

### Why it is used
To control whether nested objects are referenced or copied when duplicating a list or collection.

### How to use it
Use `.copy()` or the `copy.copy()` function for a shallow copy (copies the outer list but links nested objects). Use `copy.deepcopy()` to recursively copy all nested elements, isolating the new list completely from changes to the original.

### Code Example
```python
SHALLOW COPY = create a copy but original content are changed
DEEP COPY = creates a copy but original content are not changed

import copy
l = [1, 2, [3, 4]]
s = l.copy()
s[2][0] = 99
print(s)
print(l)

l1 = [1, 2, [3, 4]]
d = copy.deepcopy(l1)
d[2][0] = 99
print(d)
print(l1)
```

### Detailed Explanation
- `l = [1, 2, [3, 4]]`: Creates a list containing a nested list.
- `s = l.copy()`: Performs a shallow copy of list `l`.
- `s[2][0] = 99`: Modifies an element inside the nested list of shallow copy `s`.
- `print(l)`: Shows that the original list `l` also changed because the nested list reference was shared.
- `d = copy.deepcopy(l1)`: Performs a deep copy of list `l1`.
- `d[2][0] = 99`: Modifies the nested element in `d`.
- `print(l1)`: Shows that the original list `l1` remains unchanged because a completely new nested list was created.

---

## 15. ZIP AND ENUMERATE

### Why it is used
To iterate through elements along with their indices, or combine multiple iterables element-wise.

### How to use it
Use `enumerate(iterable, start=0)` to yield `(index, value)` pairs during iteration. Use `zip(iter1, iter2, ...)` to combine corresponding items from multiple sequences into tuples.

### Code Example
```python
ZIP = merges two or more iterables
ENUMERATE = returns an iterator that yields pairs of (index, value)

list1 = [1, 2, 3]
list2 = ["a", "b", "c"]
list3 = [10, 20]

zipped = zip(list1, list2, list3)
print("Zipped:", list(zipped))

enumerated = enumerate(list2,start=1)
print("Enumerated:", list(enumerated))
```

### Detailed Explanation
- `zip(list1, list2, list3)`: Groups elements from each list at index 0 into a tuple, index 1 into another, etc.
- `list(zipped)`: Converts the zip iterator into a list of tuples.
- `enumerate(list2, start=1)`: Pairs elements from `list2` with a counter starting at `1`.
- `list(enumerated)`: Converts the enumerate iterator into a list of `(index, value)` tuples.

---

## 16. LIST COMPREHENSION

### Why it is used
To construct new lists dynamically from existing collections in a concise, readable single line of code instead of a verbose `for` loop.

### How to use it
Write the expression inside square brackets: `[expression for item in iterable if condition]`. The `if` condition is optional and filters elements.

### Code Example
```python
normal way
s =[]
for i in range(11):
    s.append(i**2)
print(s)

s = [i**2 for i in range(11)]
print(s)

s=[i**2 for i in range(11) if i%2==0]
print(s)
```

### Detailed Explanation
- `s.append(i**2)`: Traditional loop method adding squared numbers to a list.
- `s = [i**2 for i in range(11)]`: Inline list comprehension replacing the loop. Iterates, squares, and appends.
- `s = [i**2 for i in range(11) if i % 2 == 0]`: Comprehension with filter condition. Only even numbers are squared and included.

---

## 17. SORT & SORTED

### Why it is used
To organize collection elements in ascending or descending order.

### How to use it
Use `list.sort()` to sort a list in-place (mutates original). Use the built-in `sorted(iterable)` function to return a new sorted list without modifying the original.

### Code Example
```python
l = [5,1,3,2,4]
s = sorted(l,reverse = True)
print(s)
l.sort(reverse= True)
print(l)
```

### Detailed Explanation
- `sorted(l, reverse=True)`: Evaluates elements, sorts them in descending order, and returns a new list. Original list `l` is unchanged.
- `l.sort(reverse=True)`: Sorts the list `l` directly in-place. Modifies the original list object.

---

## 18. TUPLES

### Why it is used
To store ordered, immutable sequences of data that cannot be changed after creation, ensuring read-only safety.

### How to use it
Define tuples using parentheses `()` or simply comma-separated values (e.g. `t = 1, 2, 3`). Access elements using indexing. They support unpacking and can be used as dictionary keys.

### Code Example
```python
tuple is immutable value are constant
t = (1,2,3,4)
print(t[0])

t= 1,2,4,5,7,8
print(t)

t = tuple([1,2,3,4])
print(t)
```

### Detailed Explanation
- `t = (1, 2, 3, 4)`: Declares a tuple using parentheses.
- `t = 1, 2, 4, 5, 7, 8`: Declares a tuple implicitly by separating values with commas (tuple packing).
- `tuple([1, 2, 3, 4])`: Converts an existing list into an immutable tuple.

---

## 19. PACKING & UNPACKING

### Why it is used
To group multiple elements into a single tuple (packing) or extract elements of a tuple/list into individual variables (unpacking) in one line.

### How to use it
Pack by assigning comma-separated values: `t = 1, 2`. Unpack by mapping to matching variables: `a, b = t`. Swap values using `a, b = b, a` without intermediate variables.

### Code Example
```python
tuple packing
t = 1,2,3,4
print(t)

tuple unpacking
a,b,c,d = t
print(a)
print(b)
print(c)
print(d)

A = 5
B = 10
A,B = B,A
print(A)
print(B)

num = ((1,2.6),(2,3),(4,5))
print(num[0][1])
```

### Detailed Explanation
- `t = 1, 2, 3, 4`: Packs four integers into tuple `t`.
- `a, b, c, d = t`: Unpacks the elements of `t` into four separate variables.
- `A, B = B, A`: Evaluates `B, A` into a tuple and unpacks it back into `A, B`, swapping their values.
- `num = ((1, 2.6), (2, 3), (4, 5))`: Declares a nested tuple.
- `num[0][1]`: Accesses the second element of the first nested tuple (evaluates to `2.6`).

---

## 20. TUPLE METHODS & FUNCTIONS

### Why it is used
To perform basic searches and lookups on immutable collections.

### How to use it
Use `.count(x)` to find occurrences of a value, `.index(x)` to find its first occurrence index, and built-in functions like `len()`, `max()`, `min()`, and `sum()`.

### Code Example
```python
t = 1,2,3,4,5,2,3
print(type(t))
print(len(t))
print(t.count(2))
print(t.index(2))
print(max(t))
print(min(t))
print(sum(t))
print(sorted(t))
print(list(t))
print(tuple(t))
```

### Detailed Explanation
- `type(t)`: Checks the variable type (class `tuple`).
- `len(t)`: Returns the number of items in the tuple.
- `t.count(2)`: Counts how many times value `2` appears in the tuple.
- `t.index(2)`: Returns the first index where value `2` resides.
- `list(t)`: Creates a mutable list containing the tuple's elements.

---

## 21. SETS THEORY

### Why it is used
To store unordered collections of unique elements, useful for membership tests and eliminating duplicates.

### How to use it
Create sets using curly braces `{}` or the `set()` constructor. Sets cannot contain mutable elements like lists (unhashable types). Sets automatically filter out duplicate values.

### Code Example
```python
s = {1,2,3,"ripan",True,2.3}
print(type(s))
print(s)

s2 = set()
print(type(s2))

s3 = {1,2,[1,2,3]}
print(s3)

my_set = set([1,2,3,"ripan"])
print(type(my_set))
print(my_set)

l= [1,1,2,3,4,4,5,5,6,6,2,7,7,8,9,9]
my_set = set(l)
print(my_set)

s = {1,2,3,1,2,3,1,2,3,4,5,5,5,5,5,6,6,6,6,7,7,8,8,9,9}   uniqueness
print(s)

s = {4,1,2,5,3}
print(s)
s.add(6)
print(s)
```

### Detailed Explanation
- `s = {1, 2, 3, "ripan", True, 2.3}`: Declares a set. Notice that order is not guaranteed when printing.
- `s2 = set()`: Creates an empty set (writing `{}` would create an empty dictionary instead).
- `set([1, 2, 3, "ripan"])`: Converts a list into a set, removing any duplicates if present.
- `s.add(6)`: Adds the element `6` to the set.

---

## 22. SETS METHODS & FUNCTIONS & OPERATORS

### Why it is used
To alter sets or perform standard mathematical operations like union, intersection, and difference.

### How to use it
Modify sets using `.add()`, `.remove()` (raises KeyError if not found), `.discard()` (safe remove), `.pop()` (removes a random item), and `.clear()`. Use operators: `|` (union), `&` (intersection), `-` (difference), and `^` (symmetric difference).

### Code Example
```python
s = {1,3,2,5,4}

s.add(67)
print(s)

s.remove(2)
print(s)

s.discard(3)
print(s)

s.clear()
print(s)

s.pop()
print(s)

s1 = {1,2,3,4}
s2 = {3,4,5,6}
s3 = {1,2,3,5}

print(s1 | s2)
print(s1.union(s2,s3))
print(s1 & s2)
print(s1.intersection(s2,s3))
print(s1 - s2)
print(s1.difference(s2,s3))
print(s1 ^ s2)
print(s1.symmetric_difference(s2))
```

### Detailed Explanation
- `.add(67)`: Adds `67` to the set.
- `.remove(2)`: Removes `2` from the set. Raises a `KeyError` if `2` is not found.
- `.discard(3)`: Removes `3` from the set safely. Does not raise an error if `3` is missing.
- `.pop()`: Removes and returns an arbitrary element from the set.
- `.clear()`: Empties the set.
- `s1.union(s2)` or `s1 | s2`: Combines unique elements from both sets.
- `s1.intersection(s2)` or `s1 & s2`: Returns only elements present in both sets.
- `s1.difference(s2)` or `s1 - s2`: Returns elements in `s1` that are not in `s2`.
- `s1.symmetric_difference(s2)` or `s1 ^ s2`: Returns elements in either `s1` or `s2`, but not both.

---

## 23. SET COMPREHENSTION

### Why it is used
To dynamically build a set containing unique values in a single-line looping structure.

### How to use it
Write `{expression for item in iterable if condition}` inside curly braces. Duplicates are automatically filtered out.

### Code Example
```python
normal way
for i in range(10):
    if i%2==0:
        print(i**2)

set comprehenstion
s = {i**2 for i in range(10) if i%2==0}
print(s)
```

### Detailed Explanation
- `s = {i for i in range(11)}`: Dynamically generates a set of unique numbers from 0 to 10.

---

## 24. FROZEN SETS

### Why it is used
To create immutable sets that cannot be modified after creation, making them hashable and suitable as dictionary keys.

### How to use it
Use the `frozenset(iterable)` constructor. They support standard set operators like union and intersection but lack modification methods like `.add()` or `.remove()`.

### Code Example
```python
fset = frozenset([1,3,2,5,4,4,6])
print(type(fset))
print(fset)

fset.add(10)

s1 = frozenset([1,2,3])
s2 = frozenset([2,3,4])

print(s1 | s2)
print(s1 & s2)
print(s1 - s2)
print(s1 ^ s2)
```

### Detailed Explanation
- `frozenset(l)`: Converts list `l` into an immutable frozen set.
- `fs.union(fs2)`: Combines frozen sets, returning a new frozen set.

---

## 25. DICTIONARY THEORY

### Why it is used
To store mappings of unique keys to values, enabling efficient, near-instantaneous key-based lookups.

### How to use it
Define dictionaries using curly braces `{'key': 'value'}` or the `dict()` constructor. Keys must be of hashable (immutable) types (like strings, numbers, or tuples).

### Code Example
```python
A dictionary is an unordered collection of key-value pairs. 
Each key must be unique and immutable (like strings, numbers, or tuples). 
Values can be of any data type.

my_dict = {}

my_dict = {"name": "Ripan", "age": 20, "courses": ["Math", "Science"]}
print(my_dict)

dict1 = dict({"name": "Ripan", "age": 20})
print(type(dict1))

dict2 = dict(name="Ripan", age=20)
print(type(dict2))

dict3 = {1:[1,2,3,4,5],2:[6,7,8,9,10],3:[11,12,13,14,15]}
print(type(dict3))

l1 = [1,2,3]
l2 = [4,5,6]
print(dict(zip(l1,l2)))

dict1 = {"name": "Ripan", "age": 20,"name": "kumar"}
print(dict1)
dict1["gender"] = "male"
print(dict1)
```

### Detailed Explanation
- `d = {"name": "Ripan", "roll": 12, "class": "cs"}`: Declares a dictionary with three key-value pairs.
- `d["name"]`: Accesses the value associated with key `"name"` (evaluates to `"Ripan"`).
- `dict([("name", "ripan"), ("roll", 12)])`: Builds a dictionary from a list of key-value tuples.

---

## 26. DICTIONARY METHODS

### Why it is used
To inspect, fetch, edit, or delete key-value pairs inside a dictionary.

### How to use it
Use `.keys()` (returns keys), `.values()` (returns values), `.items()` (returns key-value tuples), `.get(key, default)` (returns value or default if not found), `.update(dict)` (merges dicts), `.pop(key)` (removes key), `.popitem()` (removes last inserted item), and `.clear()`.

### Code Example
```python
dict1 = {"name": "Ripan", "age": 20,"city": "kumar"}
print(dict1.keys())
print(dict1.values())
print(dict1.items())

for i in dict1.items():
    print(i)

print(dict1.get('name','not found'))

dict1.update({'gender':'male','age':21})

dict1.pop("age")

dict1.popitem()

dict1.copy()

dict1.clear()

print(dict1)
```

### Detailed Explanation
- `.keys()`: Returns a dynamic view object of all dictionary keys.
- `.values()`: Returns a dynamic view object of all dictionary values.
- `.items()`: Returns a view of dictionary key-value tuples.
- `.get("name")`: Safely returns the value for `"name"`. Does not crash if the key is missing.
- `.get("age", 20)`: Returns the value for key `"age"`; if absent, returns default value `20`.
- `.update({"name": "arnab"})`: Modifies the value of key `"name"` or inserts it if missing.
- `.pop("roll")`: Removes the key `"roll"` and returns its associated value.
- `.popitem()`: Removes and returns the last inserted key-value pair as a tuple.

---

## 27. DICTIONARY FUNCTIONS

### Why it is used
To inspect size, convert types, or represent dictionaries as strings.

### How to use it
Use built-in functions like `len()`, `str()`, `type()`, and `dict()` to create copies or convert compatible structures.

### Code Example
```python
dict1 = {"name": "Ripan", "age": 20,"city": "kumar"}

print("name" in dict1)
print("name" not in dict1)
print(len(dict1))
print(any(dict1))
print(all(dict1))
print(max(dict1))
print(min(dict1))
print(list(reversed(dict1)))
print(sorted(dict1))
```

### Detailed Explanation
- `"name" in dict1`: Checks if the key `"name"` exists in dictionary `dict1`.
- `len(dict1)`: Returns the number of items (key-value pairs) in the dictionary.
- `any(dict1)`: Returns `True` if at least one dictionary key evaluates to `True`.
- `all(dict1)`: Returns `True` if all dictionary keys evaluate to `True`.
- `max(dict1)`: Returns the maximum key based on alphabetical/numeric order.
- `sorted(dict1)`: Sorts the dictionary keys and returns them as a list.

---

## 28. NESTED DICTIONARY

### Why it is used
To represent hierarchical or structured data, such as databases or JSON responses.

### How to use it
Nest dictionary structures inside dictionary values. Access deep values by chaining keys: `dict[outer_key][inner_key]`.

### Code Example
```python
student_info = {
    "student1":{
        "name": "Ripan",
        "age": 20,
        "city": "patna",
        "courses": {
            "Math": 80,
            "Science": 90,
            "english": 100
            }
    },
    "student2": {
        "name": "kumar",
        "age": 31,
        "city": "bangalore",
        "courses": {
            "Math": 40,
            "Science": 50,
            "english": 60
            }
    }
}

print(student_info)
print(student_info["courses"]["Math"])
student_info["courses"]["Math"] = 85
print(student_info["courses"]["Math"])
for student_id, details in student_info.items():
    print(student_id,details)

for student_id, details in student_info.items():
    print(student_id)
    print(details['name'])
    print(details['courses']['Math'])
    for subject, marks in details['courses'].items():
        print(subject,marks)
```

### Detailed Explanation
- `student = {"st1": {...}, "st2": {...}}`: Defines a dictionary containing nested dictionaries representing students.
- `student["st1"]["name"]`: Accesses the value of key `"name"` inside the `"st1"` dictionary.

---

## 29. DICTIONARY COMPREHENSION

### Why it is used
To construct new dictionaries programmatically in a single line of code.

### How to use it
Write `{key_expr: value_expr for item in iterable if condition}`. This is useful for mapping or transforming collections into lookup maps.

### Code Example
```python
normal way

square = {}
for i in range(1,6):
    square[i]=i*i
print(square)

dictonary comprehenstion

s = {i:i*i for i in range(1,6)}
print(s)

s = {i:i*i for i in range(1,6) if i%2==0}
print(s)
```

### Detailed Explanation
- `{i: i**2 for i in range(11)}`: Builds a dictionary where keys are integers from 0 to 10 and values are their squares.

---

## 30. FUNCTION

### Why it is used
To block reusable, modular code blocks that perform specific operations, preventing code duplication.

### How to use it
Define a function using the `def` keyword followed by the function name, arguments, colon, indented body, and optional `return` statement.

### Code Example
```python
def ripan(x,y):
    z = x+y
    return z

def new_fun(x,y):
    r = ripan(x,y)
    print(f"{r}")

new_fun(3,4)
```

### Detailed Explanation
- `def test(x, y):`: Defines a function named `test` that expects two parameters: `x` and `y`.
- `return x + y`: Returns the result of `x + y` to the caller.
- `test(5, 5)`: Calls the function, passing `5` for `x` and `5` for `y`.

---

## 31. FUNCTION ARGUMENTS TYPES

### Why it is used
To define functions that can receive inputs in flexible ways (positional, keyword, default, variable-length).

### How to use it
Declare positional parameters, parameters with default values (which are optional), `*args` to collect extra positional arguments into a tuple, and `**kwargs` to collect extra keyword arguments into a dictionary.

### Code Example
```python
def fun(name,age):
    print(name,age)

fun("ripan",21)

fun(age=21, name="ripan")

def fun1(name="xyz",age=21):
    print(name,age)

fun1("ripan",21)
fun1()

def sum_all(*ripan):
    return sum(ripan)

print(sum_all(1,2,3,4,5))

def strings(*str):
    return " ".join(str)

print(strings("hello","world"))

def info(**kwargs):
    for k,v in kwargs.items():
        print(k,v)

print(info(name="ripan",age=21,city="khowai"))
```

### Detailed Explanation
- `def test(x, y=10)`: Declares a function where `y` has a default value of `10`.
- `def sum_all(*args)`: Declares a function using `*args` (positional expansion) to accept any number of positional arguments as a tuple.
- `def info(**kwargs)`: Declares a function using `**kwargs` (keyword expansion) to accept any number of named arguments as a dictionary.

---

## 32. SCOPE OF FUNCTION

### Why it is used
To define the visibility and lifetime of variables inside and outside functions.

### How to use it
Understand that variables declared inside a function are local to that function (local scope), while variables declared at the top-level of a module are in the global scope.

### Code Example
```python
y=20
def fun():
    x=10
    print(x)
    global y
    y+=1
    print(y)
fun()

def fun(s):
    l = len(s)
    print(s)
    print(l)
fun("ripan")
```

### Detailed Explanation
- `x = 5`: Declares a global variable `x`.
- `def test()`: Declares a function.
- `x = 10` (inside function): Declares a local variable `x` that masks the global variable `x` inside the function's scope.

---

## 33. GLOBAL & NONLOCAL KEYWORD

### Why it is used
To modify variables belonging to the global scope or outer enclosing scopes from within a local function block.

### How to use it
Declare a variable as `global variable_name` or `nonlocal variable_name` within the function before assigning to it. `nonlocal` is used in nested/enclosed functions to modify variables in the outer function scope.

### Code Example
```python
y=20
def fun():
    x=10
    print(x)
    global y
    y+=1
    print(y)
fun()

def my_fun():
    x=10
    def fun():
        y=20
        nonlocal x
        x+=1
        print(x)
        print(y)
    fun()
my_fun()
```

### Detailed Explanation
- `global y`: Instructs Python that assignments to `y` in this function should modify the global variable `y` instead of creating a local variable.
- `nonlocal x`: Used inside a nested function to modify variable `x` in the enclosing (outer) function's scope.

---

## 34. LEGB RULE (local, enclosing, global, built-in)

### Why it is used
To understand Python's name resolution search order: Local, Enclosing, Global, Built-in.

### How to use it
Python searches for variables first in the Local scope (inside current function), then Enclosing scopes (nested functions), then Global scope (module-level), and finally Built-in scope.

### Code Example
```python
x=10
def outer_fun():
    x=4

    def innner_fun():
        x=6
        print(x)
    
    innner_fun()
    print(x)

outer_fun()
print(x)
```

### Detailed Explanation
- `x = 10`: Global variable.
- `x = 4` (in enclosing outer function): Enclosing variable.
- `x = 6` (in nested inner function): Local variable.
- Python resolves `x` within the nested inner function to `6` (Local), falling back to enclosing or global if not defined locally.

---

## 35. FUNCTION ARE 1ST CLASS CITIZEN

### Why it is used
To write functional code where functions behave like regular variables (can be assigned, passed as arguments, or returned from other functions).

### How to use it
Assign a function name (without parenthesis) to a variable. Pass functions as arguments to other functions (higher-order functions), or write inner functions and return them as return values.

### Code Example
```python
def hello(a):
    return a**2

print(hello(3))
print(type(hello))

a = [1,2,3,4]
a[3]

h = hello(3)
print(h)

a = [1,2,3,4,hello]
print(a[-1](6))

print(set([1]))

==========================================
==========================================

def hello():
    def other(a):
        return a
    return other
print(hello()(3))

==========================================
==========================================

def add(a,b):
        return a+b

def mul(a,b):
        return a*b

def operation(a,b,oper):
    return oper(a,b)

print(operation(1,2,add))
```

### Detailed Explanation
- `a = test`: Assigns the function object `test` to variable `a`.
- `a(5, 5)`: Calls the function using the new variable name reference.
- `def main(func, x, y)`: Defines a higher-order function that takes another function `func` as an argument and calls it.
- `return child`: A function that defines an inner function `child` and returns it as a value.

---

## 36. LAMBDA FUNCTION (ANONYMOLUS FUNCTION)

### Why it is used
To define small, temporary, anonymous (nameless) functions inline, which is useful for short-lived operations.

### How to use it
Use the syntax `lambda arg1, arg2: expression`. The expression is evaluated and returned automatically when the lambda is called.

### Code Example
```python
variable = lambda x : x**2
print(variable(3))

variable = lambda : print("hello")
print(variable())
```

### Detailed Explanation
- `variable = lambda x: x**2`: Declares an anonymous function that squares its input and assigns it to `variable`.
- `variable(3)`: Calls the lambda function, returning `9`.

---

## 37. MAP

### Why it is used
To apply a specific transformation function to all elements of an iterable and yield the results lazily.

### How to use it
Use `map(function, iterable)` to apply the function to each element. Convert the returned map iterator to a list or iterate through it directly. Often paired with lambda functions.

### Code Example
```python
map(function, operation)

l=[1,2,3,4,5]

print(list(map(lambda x : x**2, l)))
print(tuple(map(lambda x : x**2, l)))
print(set(map(lambda x : x**2, l)))

def fun1(a):
    return a*2

result = map(fun1,l)
print(list(result))
```

### Detailed Explanation
- `map(lambda x: x**2, l)`: Applies a squaring lambda function to each element of list `l`.
- `list(map(...))`: Materializes the map iterator into a concrete list.

---

## 38. FILTER

### Why it is used
To filter elements from an iterable based on a boolean criteria function.

### How to use it
Use `filter(predicate_function, iterable)`. It returns an iterator containing only elements for which the predicate returns `True`.

### Code Example
```python
SYNTAX :-
filter(function,itarable)

l = [1,2,3,4,5]

a = filter(lambda x : x%2==0 , l )
print(list(a))

def even(a):
    return a%2==0

result = filter(even,l)
print(list(result))
```

### Detailed Explanation
- `filter(lambda x: x % 2 == 0, l)`: Applies a condition check function to each element, retaining only even numbers.
- `list(filter(...))`: Converts the filter iterator into a list.

---

## 39. REDUCE

### Why it is used
To apply a rolling binary computation to sequential elements of an iterable, accumulating them into a single value.

### How to use it
Import `reduce` from the `functools` module. Run `reduce(function, iterable)`. The function takes two arguments (accumulator and current element) and returns the updated accumulator.

### Code Example
```python
SYNTAX :-
reduce(function, itarable)

from functools import reduce

l = [1,2,3,4,5]
print(reduce(lambda x,y : x+y, l))

def plus(x,y):
    return x+y

result = reduce(plus,l)
print(result)
```

### Detailed Explanation
- `reduce(lambda x, y: x + y, l)`: Adds the first two elements, then adds the result to the third, etc., returning the sum of the list.
- `reduce(lambda x, y: x if x > y else y, l)`: Performs a rolling comparison to find the maximum element.

---

## 40. ITERATOR & ITERABLE

### Why it is used
To understand and control how Python iterates through collections under the hood.

### How to use it
An iterable is any object that can return an iterator via `iter(obj)`. An iterator is an object that yields items one-by-one when `next(iterator)` is called, raising `StopIteration` when finished.

### Code Example
```python
l = [23,1,3,2]
print(dir(l))
print("__iter__" in dir(l))
print("__next__" in dir(l))

conversion between iterable to iterator using iter() function

print("__next__" in dir(iter(l)))

l2 = iter(l)
"__next__" in dir(l2)
print(next(l2))
print(next(l2))
print(next(l2))
print(next(l2))
```

### Detailed Explanation
- `iter(l)`: Obtains an iterator object from list `l`.
- `next(it)`: Retrieves the next element from the iterator. Increments internal state.

---

## 41. CUSTOM FOR LOOP

### Why it is used
To understand the inner mechanics of the `for` loop, which relies on iterators and exception handling.

### How to use it
Obtain an iterator from an iterable using `iter()`, run an infinite `while True` loop, call `next()` on the iterator, and handle the `StopIteration` exception by breaking out of the loop.

### Code Example
```python
num = [1,2,3,4,5]
def myLoop(num):
    iterator = iter(num)
    while True:
        try:
            print(next(iterator))
        except StopIteration:
            break

myLoop(num)
```

### Detailed Explanation
- `iter(l)`: Gets the iterator.
- `while True:`: Infinite loop to fetch elements.
- `next(iterator)`: Tries to get the next element.
- `except StopIteration:`: Gracefully catches the end-of-iteration exception and breaks the loop.

---

## 42. CUSTOM RANGE FUNCTION

### Why it is used
To implement custom range-like sequence generators using iterable classes.

### How to use it
Create a class that implements `__iter__(self)` (returning `self`) and `__next__(self)` which increments a counter and raises `StopIteration` when the limit is reached.

### Code Example
```python
class myRange:
    def __init__(self, start, stop, step=1):
        self.start = start
        self.stop = stop
        self.step = step
    def __iter__(self):
        return self
    def __next__(self):
        if self.start<self.stop:
            value = self.start
            self.start = self.start + self.step
            return value
        else:
            raise StopIteration

r = myRange(1,11,2)
for i in r:
    print(i)
```

### Detailed Explanation
- `def __iter__(self)`: Magic method that returns the iterator object (usually `self`).
- `def __next__(self)`: Magic method that returns the next value or raises `StopIteration` when complete.

---

## 43. GENERATORs FUNCTION

### Why it is used
To write memory-efficient functions that generate a sequence of values lazily on demand, avoiding loading the entire dataset into memory.

### How to use it
Define a function that uses the `yield` keyword. Unlike a standard function, calling a generator returns a generator object that yields elements one at a time when iterated.

### Code Example
```python
normal way but slow and time consuming using return
def fibo(n):
    l=[]
    a,b  = 0,1
    for _ in range(n):
        l.append(a)
        a,b = b,a+b
    return l

n = 10
print(fibo(n))

generated function way fast and less time consuming using yield

def fibo(n):
    a,b = 0,1
    while a<n :
        yield a
        a,b = b,a+b

for i in fibo(10):
    print(i)
```

### Detailed Explanation
- `yield i`: Emits the value `i` and suspends function state.
- `for i in test()`: Iterates through the generator, triggering code execution between yields.

---

## 44. RETURN V/S YIELD

### Why it is used
To distinguish between functions that return a final result and terminate, and generators that pause and resume execution state.

### How to use it
Use `return` to exit a function with a final result. Use `yield` to output a value, suspend function execution (saving local variable states), and wait for the next value request.

### Code Example
```python
yield

def mul():
    yield 1
    print("this is yield")
    yield 2

a = mul()
print(next(a))
print(next(a))

for i in mul():
    print(i)

return

def re(a):
    return a,a
    print("this is return")
    return a
print(re(3))
```

### Detailed Explanation
- `yield x`: Emits value `x`, saving local variables and the execution pointer.
- `return x`: Exits the function completely, destroying the function's local execution frame.

---

## 45. DECORATORS FUNCTIONS

### Why it is used
To dynamically wrap or modify the behavior of functions or classes without changing their original source code.

### How to use it
Define a decorator function that accepts the target function as an argument, defines a nested wrapper function that runs code before/after the target, and returns the wrapper. Apply it to functions using the `@decorator_name` syntax.

### Code Example
```python
example 1 :-

def deco(func):
    def fun():
        print("**************")
        func()
        print("**************")
    return fun

@deco
def hello():
    print("hello world")
hello()

example 2 :-

import time
def timedeco(func):
    def work():
        start_time = time.time()
        result = func()
        end_time = time.time()
        print(f"execution time {end_time-start_time:.5f}")
        return result
    return work
@timedeco
def base():
    print("start execution")
    time.sleep(2)

print(base())
```

### Detailed Explanation
- `def dec(func)`: Defines a decorator function taking a function `func` as an argument.
- `def inner()`: Defines the wrapper function that executes additional code and then calls the original `func()`.
- `@dec`: The syntax sugar to automatically wrap a function definition with the decorator.

---

## 46. EXCEPTION HANDELING

### Why it is used
To intercept runtime errors (like division by zero or missing keys) and handle them gracefully so the program does not crash.

### How to use it
Wrap risky code in a `try` block. Use `except ExceptionType` to catch errors, `else` to execute code if no errors occurred, and `finally` to execute cleanup code regardless of error occurrences.

### Code Example
```python
try:
    num = 10
    div = num/0

except ZeroDivisionError as a:
    print("error",a)

except Exception as e:
    print("error in the block",e)

else:
    print("no error found")

finally:
    print("finish the program")
```

### Detailed Explanation
- `try:`: Encloses code that might raise exceptions.
- `except ValueError as e:`: Catches specific `ValueError` exceptions.
- `else:`: Runs only if no exceptions were raised in the try block.
- `finally:`: Code block that is guaranteed to run, regardless of whether an error was raised or caught.

---

## 47. RAISE KEYWORD

### Why it is used
To manually trigger/throw errors when business logic or custom checks fail.

### How to use it
Use `raise ExceptionType("error message")` to trigger an exception and halt execution unless caught in a try-except block.

### Code Example
```python
creating custom error

def divide(a,b):
    if b==5:
        raise ZeroDivisionError ("here you devide as 5 it come error")
    return a/b

try:
    result = divide(10,5)
    print(result)
except ZeroDivisionError as e:
    print(e)
```

### Detailed Explanation
- `raise ValueError("cannot devide by zero")`: Halts code flow and raises a `ValueError` with a descriptive message.

---

## 48. CUSTOM EXCEPTION

### Why it is used
To create specialized, domain-specific error classes for cleaner debugging and better structured error-handling in larger applications.

### How to use it
Define a new class that inherits from the built-in `Exception` class. You can customize its `__init__` or `__str__` methods to output specialized messages.

### Code Example
```python
class myerror(Exception):
    def __init__(self,message):
        self.message = message
        super().__init__(self.message)

def get_age(age):
    if age<0:
        raise myerror("define correct age")
    return age

try:
    get_age(-5)
except myerror as e:
    print(e)
```

### Detailed Explanation
- `class myexception(Exception):`: Inherits from `Exception` to create a custom error class.
- `super().__init__(msg)`: Delegates constructor initialization to the parent Exception class.

---

## 49. EXCEPTION CHANING

### Why it is used
To throw a new exception while preserving the traceback and context of the original exception that caused it.

### How to use it
Inside an `except` block, raise the new exception using the `from` keyword: `raise NewException("msg") from original_err`.

### Code Example
```python
def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError as e:  
        raise ValueError ("invalid value for division") from e

try:
    result = divide(10,0)
except ValueError as e:
    print(e)
    print(f"{e.__cause__}")
```

### Detailed Explanation
- `raise myexception("Custom Exception") from e`: Raises `myexception` while preserving the traceback details of the original exception `e`.

---

## 50. PRINT VS LOGGIN

### Why it is used
To manage program diagnostics professionally. Logging provides diagnostic levels, output formatting, timestamps, and file logging, which `print` lacks.

### How to use it
Import the `logging` module. Configure levels using `logging.basicConfig(level=logging.INFO)`. Log statements using `logging.debug()`, `logging.info()`, `logging.warning()`, `logging.error()`, and `logging.critical()`.

### Code Example
```python
import logging
logging.basicConfig(level = logging.DEBUG)
logger = logging.getLogger(" myapp ")
logger.debug("this is debug message 10")
logger.info("this is info message 20")
logger.warning("this is warning message 30")
logger.error("this is error message 40")
logger.critical("this is critical message 50")


import logging
logging.basicConfig(
    filename='test.log',
    level = logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    filemode='w'
)
logger = logging.getLogger("myapp")
logger.debug("this is debug message 10")
logger.info("this is info message 20")
logger.warning("this is warning message 30")
logger.error("this is error message 40")
logger.critical("this is critical message 50")


import logging
logging.basicConfig(
    filename='test.log',
    level = logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    filemode='w'
)
logger = logging.getLogger(__name__)
def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError as e:  
        logger.exception("this is zero devision error")

result = divide(10,0)
```

### Detailed Explanation
- `logging.basicConfig(...)`: Configures basic properties like logging levels and output format.
- `logging.info("...")`, `logging.error("...")`: Emits messages matching specific severity levels.

---

## 51. FILE HANDLING

### Why it is used
To persist data on disk by reading and writing files.

### How to use it
Use the `open(filename, mode)` function. Modes include `'r'` (read), `'w'` (write/overwrite), `'a'` (append). You must explicitly close the file using `file.close()` to free system resources.

### Code Example
```python
f = open('example.txt','w')
f.write("this is my files " ) 
f.close()

f = open('example.txt','a')
f.write("this is append mode")
f.close()

f = open('example.txt','wb')
f.write(b"this is binary mode")
f.close()

f = open('example.txt','w')
lines = ("hello\n",'world\nripan' ) 
f.writelines(lines)
f.close()

f = open('example.txt','r')
c = f.readlines()
print(c)
```

### Detailed Explanation
- `f = open("demo.txt", "w")`: Opens (or creates) `demo.txt` in write mode.
- `f.write(...)`: Writes string content to the file.
- `f.close()`: Explicitly closes the file stream and flushes buffers.

---

## 51. FILE HANDLING CONTEXT MANAGER

### Why it is used
To persist data on disk by reading and writing files.

### How to use it
Use the `open(filename, mode)` function. Modes include `'r'` (read), `'w'` (write/overwrite), `'a'` (append). You must explicitly close the file using `file.close()` to free system resources.

### Code Example
```python
with open("example.txt",'w') as f:
    f.write("I am human\n")
    f.write("Lust word is none\n")

with open("example.txt",'r') as f:
    data = f.read(1)
    print(data)

CREATING OWN CONTEXT MANEGER

from contextlib import contextmanager

@contextmanager
def my(filename, mode):
    file = open(filename, mode)
    try:
        yield file
    finally:
        file.close()

with my('example.txt','w') as f:
    f.write("this is my own context manager")
```

### Detailed Explanation
- `f = open("demo.txt", "w")`: Opens (or creates) `demo.txt` in write mode.
- `f.write(...)`: Writes string content to the file.
- `f.close()`: Explicitly closes the file stream and flushes buffers.

---

## 52. HANDLING CSV & JSON FILE

### Why it is used
To read and write structured data interchange formats commonly used in configuration, APIs, and data science.

### How to use it
Import the `csv` or `json` modules. Use `csv.reader()` and `csv.writer()`. Use `json.dump()` / `json.load()` (for file objects) and `json.dumps()` / `json.loads()` (for strings).

### Code Example
```python
import csv

data = [
    ["name","age","city"],
    ["prince",30,"bangalore"],
    ["ripan",40,"khowai"]
]

with open('example.csv','w',newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)

with open("example.txt",'r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)


import json

data = {
    'name':'ripan',
    'age':21,
    'city':'india'
}
with open('example.json','w') as file:
    json.dump(data,file,indent=4)

with open('example.json','r') as f:
    data= json.load(f)
    print(data)
```

### Detailed Explanation
- `json.dumps(data)`: Serializes (converts) a Python dict to a JSON string.
- `json.loads(string)`: Deserializes (converts) a JSON string back to a Python dict.
- `csv.writer(f)`: Creates a CSV writer object to write rows to file `f`.

---

## 53. PICKLING & UNPICKLING

### Why it is used
To serialize Python object structures to a byte stream (pickling) and restore them back (unpickling), useful for saving application state.

### How to use it
Import the `pickle` module. Use `pickle.dump(obj, file)` in binary mode (`'wb'`) to serialize, and `pickle.load(file)` in binary mode (`'rb'`) to deserialize.

### Code Example
```python
import pickle

data = {
    'name':'ripan',
    'age':21,
    'city':'india'
}

d = {1,3,2,5,4,7,8,6,0,9}

with open('example.pkl','wb') as file:
    pickle.dump(data,file)

print(data)

with open('example.pkl','rb') as file:
    data = pickle.load(file)

print(data)
```

### Detailed Explanation
- `pickle.dump(d, f)`: Serializes dict `d` and writes it as binary data to file `f`.
- `pickle.load(f)`: Reads binary data from file `f` and reconstructs the original Python object.

---

## 54. OS & PATHLIB MODULE METHODS

### Why it is used
To navigate the directory structure, manage files, and resolve file paths cross-platform.

### How to use it
Use `os` module methods (e.g. `os.listdir()`, `os.mkdir()`, `os.path.join()`) or use the modern object-oriented `pathlib.Path` class to manage folders and verify file existences.

### Code Example
```python
import os

os.mkdir("new_directory")
os.makedirs('new_directory/sub_dir')
os.listdir('new_directory')
os.rmdir('new_directory')
os.removedirs('new_directory/sub_dir')
os.rename('example.txt','example1.txt')


import os

folder = "new"
subfolder = "subnew"
filename = "file.txt"

fullpath = os.path.join(folder,subfolder,filename)
dir_path = os.path.dirname(fullpath)

if not os.path.exists(dir_path):
    os.makedirs(dir_path)
    print(f"{dir_path}")

if not os.path.isfile(fullpath):
    with open(fullpath,'w') as file:
        file.write("this is myfile.txt")
        print(f"{fullpath}")
```

### Detailed Explanation
- `os.getcwd()`: Returns the path of the current working directory.
- `os.mkdir("test")`: Creates a new folder named `"test"`.
- `Path.cwd()`: Returns a Path object representing the current working directory.
- `.exists()`: Checks if the path refers to a file or directory that exists.

---

## 55. FILE PERMISSION

### Why it is used
To control read, write, and execution accessibility of files on the system for security and access management.

### How to use it
Use `os.chmod(path, permissions)` alongside permission masks imported from the `stat` module to modify file access control lists.

### Code Example
```python
import os
import stat

file_path = 'example1.txt'

with open(file_path, 'w') as file:
    file.write("this is a text file")

os.chmod(file_path, stat.S_IREAD)
print(f"file {file_path} has set only read only")

os.chmod(file_path, stat.S_IWRITE)
print(f"file {file_path} has set write only")
```

### Detailed Explanation
- `os.chmod("demo.txt", stat.S_IREAD)`: Configures `demo.txt` as a read-only file.

---

## 56. MODULE, PACKAGE, & LIBRARY

### Why it is used
To write modular, maintainable, and reusable codebase split into files and directories.

### How to use it
A module is a single `.py` file. A package is a directory containing modules and an `__init__.py` file. Import objects using `import module_name` or `from package.module import object`.

### Code Example
```python
Basic Import :-
import math
print(math.sqrt(16))

import with alias :-
import numpy as np
print(np.array([1,2,3,4,5]))

import spacific function or classes :-
from math import sqrt
print(sqrt(16))

import Multiple functions or classes :-
from math import sqrt,pi
print(sqrt(16))
print(pi)

importall functions or classes from a module :-
from math import *
print(sqrt(16))

import from a submodule or package :-
from datetime import datetime
print(datetime.now())
```

### Detailed Explanation
- `import math_utils`: Imports the custom module `math_utils.py`.
- `math_utils.add(3, 4)`: Calls `add` inside the module namespace.

---

## 58. CREATING OWN MODULES & PACKAGES

### Why it is used
To create custom importable components in your own projects.

### How to use it
Organize your code in subfolders containing `__init__.py` and configure paths or install them locally to enable modular imports.

### Code Example
```python
creating package in geomatry folder and module is math_utils file and use it in test.py
```

### Detailed Explanation
- `from geometry.add_sub import add`: Imports function `add` from submodule `add_sub` inside the package folder `geometry`.

---

## 59. CLASS, OBJECT, INIT & CONSTRUCTOR

### Why it is used
To implement Object-Oriented Programming (OOP), modeling real-world entities as objects with attributes (state) and methods (behavior).

### How to use it
Define classes using the `class` keyword. Create objects by calling the class. Define the special constructor `__init__(self, ...)` to initialize instance variables.

### Code Example
```python
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def get_name(self):
        return self.name
    
    def get_age(self):
        return self.age

obj = person("ripan",21)
print(obj.get_name())
print(obj.get_age())
```

### Detailed Explanation
- `class test:`: Defines a class template.
- `def __init__(self, x)`: The constructor method. Binds the input parameter `x` to the object instance attribute `self.x`.
- `t = test(5)`: Instantiates (creates) an object of class `test`, triggers the constructor, and assigns it to variable `t`.

---

## 60. PARAMETERISED & NON-PARAMETERISED CONSTRUCTOR

### Why it is used
To control whether objects are initialized with custom input values or default states.

### How to use it
A parameterized constructor defines inputs in `__init__(self, x, y)` and maps them to instance attributes. A non-parameterized constructor defines no extra inputs, initializing objects to static default states.

### Code Example
```python
class netf:
    def __init__(self,mail,password,service,amount):
        self.mail = mail
        self.password = password
        self.service = service
        self.amount = amount

        print(f"this is my mail {self.mail} and this is {self.password} and service {self.service} and amount is {self.amount} ")

myaccount = netf("ripan@gmail.com",123,"paid",200)
print(myaccount)
```

### Detailed Explanation
- `def __init__(self)`: Non-parameterized constructor. Initializes fixed default attributes.
- `def __init__(self, x, y)`: Parameterized constructor. Accepts arguments to customize instances.

---

## 61. INSTANCe & CLASS ATTRIBUTE

### Why it is used
To distinguish between state variables unique to individual objects and static variables shared across all instances of a class.

### How to use it
Define class attributes directly in the class body. Define instance attributes inside the `__init__` constructor prefixed with `self.`.

### Code Example
```python
class movie:
    new_show = "part1"

    def __init__(self,mail,password):
        self.mail = mail
        self.password = password
        self.service = "free"
        self.amount = 0
    
    def get_password(self):
        return self.password

my_acc = movie("ripan@gmail.com",123)
print(my_acc.amount)
print(movie.new_show)
```

### Detailed Explanation
- `class_val = 10`: Class attribute. Shared by all instances.
- `self.instance_val = val`: Instance attribute. Unique to each object instance.

---

## 61. INSTANCE, CLASS, STATIC METHODS

### Why it is used
To define class behaviors at different scopes: acting on instances, classes, or as pure helper utilities.

### How to use it
Instance methods accept `self` as the first argument. Class methods accept `cls` as the first argument and are decorated with `@classmethod`. Static methods do not access instance or class state and are decorated with `@staticmethod`.

### Code Example
```python
class movie:
    new_show = "part1"

    def __init__(self,mail,password):
        self.mail = mail
        self.password = password
        self.service = "free"
        self.amount = 0
    
    def get_password(self):
        return self.password

    @classmethod
    def get_new_show(cls):
        return cls.new_show

    @classmethod
    def get_new_show():
        return movie.new_show

    @classmethod
    def set_new_show(cls,show_name):
        cls.new_show = show_name

my_acc = movie("ripan@gmail.com",123)
print(my_acc.amount)        
print(movie.new_show)

print(movie.get_new_show())
movie.set_new_show("part2")
print(my_acc.get_new_show())

class my_math:
    @staticmethod
    def add(x,y):
        return x+y
    
print(my_math.add(1,3))
```

### Detailed Explanation
- `def inst_method(self)`: Instance method. Modifies instance variables.
- `@classmethod def cls_method(cls)`: Class method. Receives class namespace reference `cls`.
- `@staticmethod def st_method()`: Static method. Functions like a normal utility function isolated from class or instance state.

---

## 61. ENCAPSULATION PRIVATE & PROTECT

### Why it is used
To restrict access to internal object attributes, protecting class internals from direct external modification.

### How to use it
Prefix attribute names with a single underscore `_` (indicates protected, access by convention) or double underscore `__` (indicates private, triggers name mangling to prevent direct external access).

### Code Example
```python
class car:
    def __init__(self,make,model):
        self._make = make
        self.__model = model
    
    def _display(self):
        return "this si my car details" 

    def _display_protect(self):
        return self._make
    
    def _display_private(self):
        return self.__model
    
    def __display_private_2_example(self):
        return self._make
    
c = car(2020,"model2")
print(c._display())
print(c._display_protect())
print(c._display_private())
print(c._car__display_private_2_example())
```

### Detailed Explanation
- `self._x`: Protected attribute. Access is discouraged but allowed.
- `self.__y`: Private attribute. Python mangles name to `_ClassName__y` to prevent direct external access.

---

## 62. GETTER & SETTER METHODS

### Why it is used
To control read/write access to private attributes, allowing validation and mapping logic to run when attributes are read or written.

### How to use it
Implement custom methods like `get_value(self)` to return the attribute, and `set_value(self, val)` to validate and update the private attribute.

### Code Example
```python
class car:
    def __init__(self,make,model):
        self.__make = make                   
        self.__model = model                
    
    def get_make(self):
        return self.__make
    
    def get_model(self):
        return self.__model

    def set_make(self,make):
        self.__make = make
    
    def set_model(self,model):
        self.__model = model

c = car(2020,"model4")
print(c.get_make())
print(c.get_model())
c.set_make("2023")
c.set_model("model x")
print(c.get_make())
print(c.get_model())
```

### Detailed Explanation
- `def get_x(self)`: Returns private value.
- `def set_x(self, val)`: Validates and assigns new value to the private variable.

---

## 62. PROPERTY DECORATOR

### Why it is used
To define getters, setters, and deleters in a clean, pythonic way that allows them to be accessed like normal public attributes.

### How to use it
Decorate a getter method with `@property`. Decorate its setter method with `@property_name.setter` to handle assignments transparently.

### Code Example
```python
class car:
    def __init__(self,make,model):
        self.__make = make                   
        self.__model = model
    
    @property
    def make(self):
        return self.__make
    
    @make.setter
    def make(self,make):
        self.__make = make

c = car(2020,"model 3")

print(c.make)
c.make = 2021
print(c.make)
```

### Detailed Explanation
- `@property`: Decorates a getter method, enabling it to be read as an attribute (e.g. `obj.x` instead of `obj.x()`).
- `@x.setter`: Decorates a setter method, enabling direct assignment syntax (e.g. `obj.x = 10`).

---

## 63. SINGLE INHERITANCE

### Why it is used
To create a child class that inherits all properties and methods from a single parent class, reducing code repetition.

### How to use it
Define a child class by passing the parent class name in parentheses: `class Child(Parent):`.

### Code Example
```python
class Animal:
    def __init__(self,name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes as sound"
    
class Dog(Animal):
    def dog_speak(self):
        return f"{self.name} barks"
    
D = Dog("dog")
print(D.dog_speak())
```

### Detailed Explanation
- `class child(parent):`: Establishes that class `child` inherits all attributes and methods of class `parent`.

---

## 64. MULTIPLE INHERITANCE

### Why it is used
To create a child class that inherits behaviors and attributes from multiple parent classes.

### How to use it
Define the class with multiple parents: `class Child(Parent1, Parent2):`. Python uses Method Resolution Order (MRO) to determine the search path for attributes, accessible via `Child.mro()`.

### Code Example
```python
example 1 :-
class dog:
    def first(self):
        return "bow-bow"
    
class cat:
    def second(self):
        return "meo-meo"
    
class animal(dog,cat):
    def check(self):
        print(self.first(),self.second())
    
c = animal()
print(c.check())

example 2 :-
class dog:
    def bark(self):
        print("dog bow-bow")
    
class cat:
    def __init__(self,color):
        self.color = color

class animal(dog,cat):
    def __init__(self,color):
        cat.__init__(self,color)

    def prani(self):
        self.bark()
        print(self.color)

obj = animal("red")
obj.prani()
obj.bark()
```

### Detailed Explanation
- `class child(p1, p2):`: Child inherits from parent classes `p1` and `p2`.
- `child.mro()`: Shows the search order hierarchy Python resolves when calling inherited attributes/methods.

---

## 65. MULTILEVEL INHERITANCE

### Why it is used
To model hierarchical relationships where classes inherit through chains of parent classes (e.g. Grandparent -> Parent -> Child).

### How to use it
Inherit sequentially: `class Parent(Grandparent):` and then `class Child(Parent):`.

### Code Example
```python
class animal:
    def __init__(self,name):
        self.name = name
    
    def speak1(self):
        return f"{self.name} make a sound"

class dog(animal):
    def speak2(self):
        return f"{self.name} bark"

class cat(dog):
    def speak3(self):
        return f"{self.name} meow"  

cat = cat("meow") 
print(cat.speak3())
```

### Detailed Explanation
- `class child(parent):`: child inherits parent which inherits grandparent, forming a multi-tiered inheritance chain.

---

## 66. HIERARCHICAL INHERITANCE

### Why it is used
To allow multiple distinct subclasses to inherit from a single common parent class.

### How to use it
Define multiple classes that parent the same class: `class Child1(Parent):` and `class Child2(Parent):`.

### Code Example
```python
class animal:
    def __init__(self,name):
        self.name = name
    
    def speak(self):
        return f"{self.name} make a sound"

class dog(animal):
    def speak1(self):
        return f"{self.name} bow"

class cat(animal):
    def speak1(self):
        return f"{self.name} meow"  

cat = cat("meow") 
print(cat.speak1())

dog = dog("bow") 
print(dog.speak1())
```

### Detailed Explanation
- `class child1(parent)`, `class child2(parent)`: Both classes share the same parent class namespace.

---

## 67. METHOD OVERRIDING

### Why it is used
To redefine parent class methods in subclasses to implement specialized child-specific behaviors.

### How to use it
Write a method in the subclass with the exact same name and signature as the method in the parent class. Python will call the child's version when invoked on child objects.

### Code Example
```python
class animal:
    def __init__(self,name):
        self.name = name
    
    def speak(self):
        return f"{self.name} make a sound"

class dog(animal):
    def speak(self):
        return f"{self.name} bow"

dog = dog("bow") 
print(dog.speak())
```

### Detailed Explanation
- Redefining method `test(self)` inside `child` overrides the method of the same name in the `parent` class.

---

## 68. SUPER KEYWORD

### Why it is used
To invoke methods or access constructors of parent classes from inside subclass methods, facilitating proper inheritance execution.

### How to use it
Call `super().method_name(...)` to call the parent version. Most commonly used in `__init__` constructors: `super().__init__(...)`.

### Code Example
```python
example 1:-
class animal:
    def __init__(self,name):
        self.name = name
    
    def speak(self):
        return f"{self.name} make a sound"

class dog(animal):
    def speak(self):
        parent_super = super().speak()
        return f"{self.name} and {parent_super}"

dog = dog("tommy") 
print(dog.speak())

example 2:-
class animal:
    def __init__(self,name):
        self.name = name

class dog(animal):
    def __init__(self,name,breed):
        super().__init__(name)
        self.breed = breed
    
    def check(self):
        print(f"{self.name} and {self.breed}")

d = dog("tommy","gk")
d.check()

example 3:-
class parent1:
    def method(self):
        print("method 1")

class parent2:
    def method(self):
        print("method 2")

class child(parent1,parent2):
    def method(self):
        super().method()
        super(parent1,self).method()

c = child()
c.method()
```

### Detailed Explanation
- `super().__init__(...)`: Triggers the parent constructor to initialize parent attributes.
- `super().method()`: Triggers the parent implementation of a method.

---

## 69. POLYMORPHISM

### Why it is used
To execute operations on different object types through a single common interface, allowing flexible code designs.

### How to use it
Implement methods with the same name across unrelated classes (duck typing) or inherit and override parent class methods.

### Code Example
```python
class Tiger:
    def nature(self):
        print("tiger is dengerious")
    
    def color(self):
        print("orange and strip")

class Elephant:
    def nature(self):
        print("it is calm and harmless")

    def color(self):
        print("grayies black")

t = Tiger()
e = Elephant()

t.color()
e.color()
```

### Detailed Explanation
- Different class objects calling the same method name (e.g., `obj.intro()`) executes class-specific behaviors dynamically.

---

## 70. ABSTRUCT METHODS AND CLASS

### Why it is used
To define abstract templates/interfaces that child classes are required to implement, preventing direct instantiation of the template class.

### How to use it
Inherit from `abc.ABC` and decorate base interface methods with `@abstractmethod` from the `abc` module. Subclasses must override all abstract methods to be instantiated.

### Code Example
```python
from abc import ABC, abstractmethod

class shape(ABC):
    def __init__(self,name):
        self.name = name

    @abstractmethod
    def area(self):
        pass

    def describe(self):
        return f"this is my describe of {self.name}"
    
class Rectangle(shape):
    def __init__(self,width,height):
        super().__init__("rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

rec = Rectangle(3,4)
print(rec.area())
```

### Detailed Explanation
- `class test(ABC):`: Defines `test` as an abstract base class.
- `@abstractmethod`: Declares an abstract method that subclasses must override.

---

## 71. DUNDER METHOD & MAGIC METHOD

### Why it is used
To define custom behaviors for objects that are implicitly triggered by built-in Python syntax operations.

### How to use it
Override double-underscore methods, such as `__str__()` (for `print()` and user display), `__repr__()` (for debug/developer view), `__len__()` (for `len()`), and `__getitem__()` (for bracket syntax).

### Code Example
```python
class person:
    def __init__(self,name, age):
        self.name = name
        self.age = age
        print(f"{self.name} and {self.age}")

p = person("ripan",12)


class person:
    def __init__(self,name, age):   
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"{self.name} and {self.age}"

p = person("ripan",12)
print(p)


class person:
    def __init__(self,name, age):
        self.name = name
        self.age = age
    
    def __repr__(self):
        return f"{self.name} age is {self.age}"

p = person("ripan",12)
print(p)
print(repr(p))


from typing import Any
class adder:
    def __init__(self,initial_value):
        self.initial_value = initial_value
    
    def __call__(self,value):
        return self.initial_value + value
    
a = adder(5)
print(a(10))

class mylist:
    def __init__(self,*args):
        self.item = list(args)
    
    def __len__(self):
        return len(self.item)

l = mylist(1,2,44,3)
print(len(l))



class countdown:
    def __init__(self,start):
        self.start = start
    
    def __iter__(self):
        self.current = self.start
        return self

    def __next__(self):
        if self.current<=0:
            raise StopIteration
        self.current-=1
        return self.current

c = countdown(5)
for i in c:
    print(i)
```

### Detailed Explanation
- `__str__(self)`: Customizes output when printing the object.
- `__repr__(self)`: Customizes output when representing the object in debug view.
- `__len__(self)`: Customizes behavior of `len(obj)`.
- `__getitem__(self, index)`: Customizes behavior of brackets `obj[index]`.

---

## 72. OPERATOR OVERLOADING

### Why it is used
To customize the behavior of standard operators (like `+`, `-`, `*`, `==`) when applied to custom objects.

### How to use it
Override the corresponding magic methods inside the class, such as `__add__(self, other)` for `+`, `__sub__()` for `-`, and `__eq__()` for `==`.

### Code Example
```python
class test:
    def __init__(self,a):
        self.a = a
    
    def __add__(self,other):
        return self.a + other.a

t1 = test(1)
t2 = test(2)

print(t1+t2)
```

### Detailed Explanation
- `def __add__(self, other)`: Overloads the `+` operator, defining custom behavior when adding two objects of this class.

---

