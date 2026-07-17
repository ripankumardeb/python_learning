"""
Code: ripan_1000
Progress: Question 17 / 1000

Task: Valid Parentheses (LeetCode #20 variation)

Write a program that does the following:
1. Ask the user to input a string containing only the characters '(', ')', '{', '}', '[' and ']'.
2. Determine if the input string is valid.
3. Print True if it is valid, and False otherwise.

An input string is valid if:
- Open brackets must be closed by the same type of brackets.
- Open brackets must be closed in the correct order.
- Every close bracket has a corresponding open bracket of the same type.

(Hint: You can use a list as a "stack". When you see an opening bracket, append it. When you see a closing bracket, pop the last opening bracket and check if they match).

Example 1:
Input: ()
Output: True

Example 2:
Input: ()[]{}
Output: True

Example 3:
Input: (]
Output: False

Write your code below! Let me know when you are done.
"""

# Write your code here:

s = input("Enter brackets: ").split()

