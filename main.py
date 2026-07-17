# ==========================================
# 1. PRINTING AND VARIABLES
# ==========================================
# a = 5  # Assign integer value 5 to variable a
# b = print("hello" , 4, 'a', True, sep="~", end="!" ) # Print multiple values with a custom separator '~' and end character '!'
# print(type(a)) # Print the data type of variable a

# ==========================================
# 2. INPUT AND FORMATTING
# ==========================================
# a,b= input("enter numbers : ").split(",") # Take string input, split by comma, and assign to multiple variables
# print(a,b) # Print the values as strings
# print(int(a),int(b)) # Typecast string values to integers and print them

# name = input("enter your name : ") # Take string input for name
# age = input("enter your age : ")   # Take string input for age
# print("hello, my name is {}, I am {} years old".format(name,age)) # String formatting using .format() method
# print(f"hello, my name is {name}, I am {age} years old") # String formatting using f-strings

# ==========================================
# 3. LOGICAL OPERATORS (and, or, not)
# ==========================================
# a = 10
# b = 20
# if a<20 or not b>19: # Use logical OR and logical NOT operators in a conditional statement
#     print("true")
# else:
#     print("false")

# ==========================================
# 4. BITWISE OPERATORS (&, |, ^, <<, >>)
# ==========================================
# Bitwise Operators Demonstration
# 5 in binary is 0101
# 3 in binary is 0011

# a = 5
# b = 3
# print(f"a ({a}) in binary: {bin(a)}")
# print(f"b ({b}) in binary: {bin(b)}")
# print(f"a & b (AND): {a & b}")   # 0101 & 0011 = 0001 (1)
# print(f"a | b (OR):  {a | b}")   # 0101 | 0011 = 0111 (7)
# print(f"a ^ b (XOR): {a ^ b}")   # 0101 ^ 0011 = 0110 (6)
# print(f"a << 1 (LShift): {a << 1}") # 1010 (10)
# print(f"a >> 1 (RShift): {a >> 1}") # 0010 (2)


# ==========================================
# 5. IDENTITY OPERATORS (is, is not)
# ==========================================
# a= "something"
# b= "something"
# print(a is b)       # Check if 'a' and 'b' refer to the same object in memory (Identity check)
# print(a is not b)   # Check if 'a' and 'b' do NOT refer to the same object in memory

# a= [1,2,3]
# b= [1,2,3]
# print(a is b)       # Returns False because lists are mutable and created at different memory locations
# print(a is not b)   # Returns True


# ==========================================
# 6. MEMBERSHIP OPERATORS (in, not in)
# ==========================================
# a= "something"
# print("r" in a)     # Check if 'r' is present in string 'a' (Membership check)
# print("r" not in a) # Check if 'r' is NOT present in string 'a'


# ==========================================
# 7. LOOP (for, while, do-while)
# ==========================================

# for i in range(1,11,2): # For loop iterating from 1 to 10 with a step of 2
#     print(i)

# x=1
# while x<11:             # While loop executing as long as x is less than 11
#     print(x)
#     x+=1                # Increment x by 1

# ==========================================
# 8. PASS KEYWORD
# ==========================================

# if 1==1:
#     pass # 'pass' acts as a placeholder for an empty block of code

# ==========================================
# 9. STRING FUNCTIONALITY
# ==========================================
# value = "something"
# str = "   hello world world {}   "
# print(str.strip())          # Remove leading and trailing whitespaces
# print(str.lstrip())         # Remove leading whitespaces (left strip)
# print(str.rstrip())         # Remove trailing whitespaces (right strip)

# print(str.replace("hello","world")) # Replace occurrences of 'hello' with 'world'
# print(str.find("hello"))    # Return the lowest index of the substring 'hello', returns -1 if not found
# print(str.rfind("world"))   # Return the highest index of the substring 'world', returns -1 if not found
# print(str.index("world"))   # Return the lowest index of 'world', raises ValueError if not found
# print(str.rindex("world"))  # Return the highest index of 'world', raises ValueError if not found
# print(str.format(value))    # Format the string by replacing {} with the given value
# print(len(str))             # Return the length of the string
# print(str.count("world"))   # Count the number of non-overlapping occurrences of 'world'
# print(str.upper())          # Convert the string to uppercase
# print(str.lower())          # Convert the string to lowercase
# print(str.capitalize())     # Capitalize the first character of the string
# print(str.title())          # Capitalize the first character of every word in the string


# ==========================================
# 10. ESCAPE SEQUENCES
# ==========================================
# print("my name\n is ripan")    # \n creates a new line
# print("my name\t is ripan")    # \t adds a horizontal tab
# print("my name\\ is ripan\\")  # \\ prints a literal backslash
# print("my name \"is ripan\"")  # \" allows printing a literal double quote
# print("my name is\r ripan ")   # \r carriage return (moves cursor to start of line)
# print("my name is\b ripan ")   # \b backspace (removes previous character)
# print("my name is \f ripan ")  # \f form feed

# ==========================================
# 11. REGULAR EXPRESSIONS (re module)
# ==========================================
# import re
# pattern = r"\d+" # match one or more digits 
# a = "1234abc456"
# match = re.match(pattern,a) # re.match() checks for a match only at the beginning of the string
# print(match.group())        # group() returns the string matched by the RE

# import re
# pattern = r"\d+" # match one or more digits 
# a = "abc1234"
# search = re.search(pattern,a) # re.search() scans through string looking for the first location where the RE matches
# print(search.group())

# import re
# pattern = r"\d+" # match one or more digits 
# a = "1234abc456"
# findall = re.findall(pattern,a) # re.findall() returns all non-overlapping matches as a list of strings
# print(findall)

# import re
# pattern = r"\d+" # match one or more digits 
# a = "1234abc456"
# match = re.finditer(pattern,a)  # re.finditer() returns an iterator yielding match objects over all non-overlapping matches
# for i in match:
#     print(i.group() , i.span()) # span() returns a tuple containing the (start, end) positions of the match

# import re
# pattern = r"\d+" # match one or more digits 
# a = "1234abc456"
# new = re.sub(pattern, "X", a)   # re.sub() replaces the leftmost non-overlapping occurrences of pattern with the replacement string "X"
# print(new)

# import re
# pattern = r"\d+" # match one or more digits 
# a = "1234abc456"
# splits = re.split(pattern,a)    # re.split() splits string by the occurrences of pattern
# print(splits)

# import re
# text = "please contect us at support@gmail.com or test12@gmail.com or ripan12@gmail.com"
# pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}" # Regular expression pattern for validating an email address
# email_address = re.findall(pattern,text) # Extract all valid email addresses from the text
# print(email_address)

# import re
# number = "12-23-344 this is my number"
# result = re.sub(r"\d","*",number) # Replace every single digit in the string with an asterisk '*'
# print(result)

# import re
# text = "apple,banana;orange:grape"
# splits = re.split(",|;|:" , text) # Split string by comma, semicolon, or colon
# print(splits)

# s1 = "hello" #if string contains only letters no spaces allowed
# s2 = "12345" #if string contains only numbers no spaces allowed
# s3 = "hello123" #if string contains only letters and numbers no spaces allowed
# print(s1.isalpha())  # Return True if all characters in the string are alphabets
# print(s2.isdigit())  # Return True if all characters in the string are digits
# print(s3.isalnum())  # Return True if all characters are alphanumeric (letters or numbers)


# ==========================================
# 12. LIST OPERATIONS
# ==========================================
# b = [1,"2",[1,2,3],3+3, True, [2,'e',5,3]] # Create a list containing different data types, including a nested list
# print(type(b))       # Check type of variable b (will be list)
# print(b[3])          # Access element at index 3 (value is 6)
# print(b[0:3])        # Slice list from index 0 up to 2
# print(b[4::-2])      # Slice backwards starting from index 4 with a step size of 2
# print(b[::])         # Slice the entire list (creates a shallow copy)
# print(b[::2])        # Slice the entire list with a step of 2 (every other element)
# print(b[0:5:2])      # Slice from index 0 up to 4 with a step of 2
# print(b[5][1::-1])   # Access nested list at index 5 and slice it backwards from index 1
# print(b[5][1:3])     # Access nested list at index 5 and slice it from index 1 to 2

# l1 = [1, 2, 3]
# l2 = [4, 5, 6,2,1]
# l3 = l1+l2
# # a=3
# # print(l1+l2)  # Concatenate lists l1 and l2
# # print(l1*3)  # repetation operation
# # print(len(l1))  # length of list
# # print(max(l1))    # maximum of list
# # print(min(l1))    # minimum of list
# # print(sorted(l3))   # sort the list
# # print(sum(l1))    # sum of list
# print(list(reversed(l3)))     # reverse the list

# ==========================================
# 13. LIST MODIFICATION
# ==========================================

# l = [1, 2, 3,4 ,5,6,7,8]
# l.append(10)          #add items at the end of the list
# l.extend([11,12])     #add multiple items at the end of the list
# l.insert(2,2.5)       #insert 2.5 at index 2
# l.remove(1)           #remove first occurance of 1
# l.pop()               #remove last item from list
# l.pop(2)              #remove item at index 2
# r = l.copy()          #copy the list
# l.clear()             #remove all items from list
# del l                 #delete list
# print(l)

# ==========================================
# 14. SHALLOW COPY & DEEP COPY
# ==========================================
# SHALLOW COPY = create a copy but original content are changed
# DEEP COPY = creates a copy but original content are not changed

# import copy
# l = [1, 2, [3, 4]]
# s = l.copy()
# s[2][0] = 99
# print(s)
# print(l)

# l1 = [1, 2, [3, 4]]
# d = copy.deepcopy(l1)
# d[2][0] = 99
# print(d)
# print(l1)


# ==========================================
# 15. ZIP AND ENUMERATE
# ==========================================
# ZIP = merges two or more iterables
# ENUMERATE = returns an iterator that yields pairs of (index, value)

# list1 = [1, 2, 3]
# list2 = ["a", "b", "c"]
# list3 = [10, 20]

# # zip() combines elements from multiple iterables into tuples
# zipped = zip(list1, list2, list3)
# print("Zipped:", list(zipped))  # Converting iterator to list to display all elements

# # enumerate() adds a counter to an iterable, returning (index, element) pairs
# enumerated = enumerate(list2,start=1)
# print("Enumerated:", list(enumerated))  # Converting iterator to list to display all elements

# ==========================================
# 16. LIST COMPREHENSION
# ==========================================

# normal way
# s =[]
# for i in range(11):
#     s.append(i**2)
# print(s)

# # List Comprehension
# s = [i**2 for i in range(11)]
# print(s)

# s=[i**2 for i in range(11) if i%2==0]
# print(s)

# ==========================================
# 17. SORT & SORTED
# ==========================================

# l = [5,1,3,2,4]
# s = sorted(l,reverse = True)   #sorted() does not modify the original list
# print(s)
# l.sort(reverse= True)          #sort() modifies the original list
# print(l)

# ==========================================
# 18. TUPLES
# ==========================================
# tuple is immutable value are constant
# t = (1,2,3,4)
# print(t[0])

# t= 1,2,4,5,7,8
# print(t)

# t = tuple([1,2,3,4])
# print(t)

# ==========================================
# 19. PACKING & UNPACKING
# ==========================================
# tuple packing
# t = 1,2,3,4
# print(t)

# tuple unpacking
# a,b,c,d = t
# print(a)
# print(b)
# print(c)
# print(d)

# A = 5
# B = 10
# A,B = B,A
# print(A)
# print(B)

# num = ((1,2.6),(2,3),(4,5))
# print(num[0][1])

# ==========================================
# 20. TUPLE METHODS & FUNCTIONS
# ==========================================

# t = 1,2,3,4,5,2,3
# print(type(t))    # get type of variable
# print(len(t))       # get length of variable
# print(t.count(2))   # count occurrence of value
# print(t.index(2))   # index of first occurrence of value
# print(max(t))       # maximum value
# print(min(t))       # minimum value
# print(sum(t))       # sum of all values
# print(sorted(t))    # sort the tuple
# print(list(t))      # convert tuple to list
# print(tuple(t))     # convert tuple to tuple

# ==========================================
# 21. SETS THEORY
# ==========================================

# s = {1,2,3,"ripan",True,2.3}
# print(type(s))
# print(s) # note that set does not maintain any order

# s2 = set()  # empty set
# print(type(s2))

# s3 = {1,2,[1,2,3]}  #unhashable data type error
# print(s3)

# my_set = set([1,2,3,"ripan"]) # convert list to set
# print(type(my_set))
# print(my_set)

# l= [1,1,2,3,4,4,5,5,6,6,2,7,7,8,9,9]
# my_set = set(l)
# print(my_set)

# s = {1,2,3,1,2,3,1,2,3,4,5,5,5,5,5,6,6,6,6,7,7,8,8,9,9}   uniqueness
# print(s)

# s = {4,1,2,5,3}     # unordered to ordered
# print(s)
# s.add(6)            # add single item (mutable) but it has not indexing
# print(s)

# ==========================================
# 22. SETS METHODS & FUNCTIONS & OPERATORS
# ==========================================

# s = {1,3,2,5,4}

# s.add(67)            #add single item
# print(s)

# s.remove(2)          #remove item if item not found it will raise an error
# print(s)

# s.discard(3)         #remove item if item not found it will not raise an error
# print(s)

# s.clear()            #remove all items
# print(s)

# s.pop()              #remove first item of the set (random item)
# print(s)

# s1 = {1,2,3,4}
# s2 = {3,4,5,6}
# s3 = {1,2,3,5}

# print(s1 | s2)                        #union operator
# print(s1.union(s2,s3))                #union method
# print(s1 & s2)                        #intersection operator
# print(s1.intersection(s2,s3))         #intersection method
# print(s1 - s2)                        #difference operator
# print(s1.difference(s2,s3))           #difference method
# print(s1 ^ s2)                        #symmetric difference operator
# print(s1.symmetric_difference(s2))    #symmetric difference method

# ==========================================
# 23. SET COMPREHENSTION
# ==========================================

# normal way
# for i in range(10):
#     if i%2==0:
#         print(i**2)

# set comprehenstion
# s = {i**2 for i in range(10) if i%2==0}
# print(s)

# ==========================================
# 24. FROZEN SETS
# ==========================================

# fset = frozenset([1,3,2,5,4,4,6])   # immutable,ordered,unique
# print(type(fset))
# print(fset)

# fset.add(10)   # error

# s1 = frozenset([1,2,3])
# s2 = frozenset([2,3,4])

# print(s1 | s2)      #union
# print(s1 & s2)      #intersection
# print(s1 - s2)      #difference
# print(s1 ^ s2)      #symmetric difference  


# ==========================================
# 25. DICTIONARY THEORY
# ==========================================

# A dictionary is an unordered collection of key-value pairs. 
# Each key must be unique and immutable (like strings, numbers, or tuples). 
# Values can be of any data type.

# my_dict = {}  # empty dictionary

# my_dict = {"name": "Ripan", "age": 20, "courses": ["Math", "Science"]}
# print(my_dict)

# dict1 = dict({"name": "Ripan", "age": 20})
# print(type(dict1))

# dict2 = dict(name="Ripan", age=20)
# print(type(dict2))

# dict3 = {1:[1,2,3,4,5],2:[6,7,8,9,10],3:[11,12,13,14,15]}
# print(type(dict3))

# l1 = [1,2,3]
# l2 = [4,5,6]
# print(dict(zip(l1,l2)))   # combine two list into dictionary   

# dict1 = {"name": "Ripan", "age": 20,"name": "kumar"}
# print(dict1)
# dict1["gender"] = "male"                # mutable
# print(dict1)                            # key should be unique and immutable and select last value of that key

# ==========================================
# 26. DICTIONARY METHODS
# ==========================================

# dict1 = {"name": "Ripan", "age": 20,"city": "kumar"}
# print(dict1.keys())       # return keys
# print(dict1.values())     # return values
# print(dict1.items())      # return key-value pairs

# for i in dict1.items():
#     print(i)

# print(dict1.get('name','not found'))    # return 'name' if found else return 'not found' 

# dict1.update({'gender':'male','age':21})  # update the values

# dict1.pop("age")   # remove key-value pair and return value

# dict1.popitem()   # remove and return last item

# dict1.copy()      # copy the dictionary

# dict1.clear()     # clear the dictionary

# print(dict1)

# ==========================================
# 27. DICTIONARY FUNCTIONS
# ==========================================

# dict1 = {"name": "Ripan", "age": 20,"city": "kumar"}

# print("name" in dict1)        # get key present or not
# print("name" not in dict1)    # get key present or not
# print(len(dict1))             # get length of dictionary
# print(any(dict1))             # get any key present or not
# print(all(dict1))             # get all keys present or not
# print(max(dict1))             # get maximum key
# print(min(dict1))             # get minimum key
# print(list(reversed(dict1)))  # get reversed dictionary
# print(sorted(dict1))          # get sorted dictionary

# ==========================================
# 28. NESTED DICTIONARY
# ==========================================

# student_info = {
#     "student1":{
#         "name": "Ripan",
#         "age": 20,
#         "city": "patna",
#         "courses": {
#             "Math": 80,
#             "Science": 90,
#             "english": 100
#             }
#     },
#     "student2": {
#         "name": "kumar",
#         "age": 31,
#         "city": "bangalore",
#         "courses": {
#             "Math": 40,
#             "Science": 50,
#             "english": 60
#             }
#     }
# }

# print(student_info)
# print(student_info["courses"]["Math"])      # show nested value
# student_info["courses"]["Math"] = 85      # modify nested value
# print(student_info["courses"]["Math"])      # show modified nested value
# for student_id, details in student_info.items():
#     print(student_id,details)

# for student_id, details in student_info.items():
    # print(student_id)
    # print(details['name'])
    # print(details['courses']['Math'])
    # for subject, marks in details['courses'].items():
    #     print(subject,marks)

# ==========================================
# 29. DICTIONARY COMPREHENSION
# ==========================================

# normal way

# square = {}
# for i in range(1,6):
#     square[i]=i*i
# print(square)

# dictonary comprehenstion

# s = {i:i*i for i in range(1,6)}
# print(s)

# s = {i:i*i for i in range(1,6) if i%2==0}
# print(s)

# ==========================================
# 30. FUNCTION
# ==========================================

# def ripan(x,y):
#     z = x+y
#     return z

# def new_fun(x,y):
#     r = ripan(x,y)
#     print(f"{r}")

# new_fun(3,4)

# ==========================================
# 31. FUNCTION ARGUMENTS TYPES
# ==========================================

# def fun(name,age):
#     print(name,age)

# fun("ripan",21)           # positional argument

# fun(age=21, name="ripan")   # keyword argument

# def fun1(name="xyz",age=21):    # default paramiter
#     print(name,age)

# fun1("ripan",21)
# fun1()                          # default argument   

# def sum_all(*ripan):            # variable length argument
#     return sum(ripan)           # (we don't know how many variable are come in this paramiter)

# print(sum_all(1,2,3,4,5))

# def strings(*str):
#     return " ".join(str)

# print(strings("hello","world"))

# def info(**kwargs):                 # keyword variable argument (**)
#     for k,v in kwargs.items():
#         print(k,v)

# print(info(name="ripan",age=21,city="khowai"))

# ==========================================
# 32. SCOPE OF FUNCTION
# ==========================================

# y=20
# def fun():
#     x=10       # x define local variable
#     print(x)
#     global y    # y is global variable so can't change if change use this 
#     y+=1
#     print(y)
# fun()

# def fun(s):
#     l = len(s)      # built in scope (use it anywhere in python)
#     print(s)
#     print(l)
# fun("ripan")

# ==========================================
# 33. GLOBAL & NONLOCAL KEYWORD
# ==========================================

# y=20
# def fun():
#     x=10       # x define local variable
#     print(x)
#     global y    # y is global variable so can't MODIFY if MODIFY use this keyword
#     y+=1
#     print(y)
# fun()

# def my_fun():
#     x=10
#     def fun():
#         y=20
#         nonlocal x   # encoding variable MODIFY with nonlocal keyword
#         x+=1
#         print(x)
#         print(y)
#     fun()
# my_fun()

# ==========================================
# 34. LEGB RULE (local, enclosing, global, built-in)
# ==========================================

# x=10                    # global variable
# def outer_fun():
#     x=4                 # enclosing variable

#     def innner_fun():
#         x=6             # local variable
#         print(x)
    
#     innner_fun()
#     print(x)

# outer_fun()
# print(x)

# ==========================================
# 35. FUNCTION ARE 1ST CLASS CITIZEN
# ==========================================

# def hello(a):
#     return a**2

# print(hello(3))
# print(type(hello))

# a = [1,2,3,4]
# a[3]

# h = hello(3)
# print(h)

# a = [1,2,3,4,hello]
# print(a[-1](6))

# print(set([1]))         # mutable function

# ==========================================
###  FUNCTION CAN BE RETURN FUNCTION
# ==========================================

# def hello():
#     def other(a):
#         return a
#     return other
# print(hello()(3))

# ==========================================
###  FUNCTION AS ARGUMENT
# ==========================================

# def add(a,b):
#         return a+b

# def mul(a,b):
#         return a*b

# def operation(a,b,oper):
#     return oper(a,b)

# print(operation(1,2,add))

# ==========================================
# 36. LAMBDA FUNCTION (ANONYMOLUS FUNCTION)
# ==========================================

# variable = lambda x : x**2
# print(variable(3))

# variable = lambda : print("hello")
# print(variable())

# ==========================================
# 37. MAP
# ==========================================

## SYNTEX :-
# map(function, operation)

# l=[1,2,3,4,5]

# print(list(map(lambda x : x**2, l)))
# print(tuple(map(lambda x : x**2, l)))
# print(set(map(lambda x : x**2, l)))

# def fun1(a):
#     return a*2

# result = map(fun1,l)
# print(list(result))

# ==========================================
# 38. FILTER
# ==========================================

# SYNTAX :-
# filter(function,itarable)

# l = [1,2,3,4,5]

# a = filter(lambda x : x%2==0 , l )
# print(list(a))

# def even(a):
#     return a%2==0

# result = filter(even,l)
# print(list(result))

# ==========================================
# 39. REDUCE
# ==========================================

# SYNTAX :-
# reduce(function, itarable)

# from functools import reduce

# l = [1,2,3,4,5]
# print(reduce(lambda x,y : x+y, l))

# def plus(x,y):
#     return x+y

# result = reduce(plus,l)
# print(result)

# ==========================================
# 40. ITERATOR & ITERABLE
# ==========================================

# l = [23,1,3,2]
# print(dir(l))                 # if found __iter__ it is iterable else if found __next__ it is iterator
# print("__iter__" in dir(l))     # <- iterable check
# print("__next__" in dir(l))     # <- iterator check

# conversion between iterable to iterator using iter() function

# print("__next__" in dir(iter(l)))  # <- check and convert

# l2 = iter(l)            # <- convert
# "__next__" in dir(l2)   # <- check
# print(next(l2))         # <- print first element
# print(next(l2))
# print(next(l2))
# print(next(l2))

# ==========================================
# 41. CUSTOM FOR LOOP
# ==========================================
# num = [1,2,3,4,5]
# def myLoop(num):
#     iterator = iter(num)
#     while True:
#         try:
#             print(next(iterator))
#         except StopIteration:
#             break

# myLoop(num)

# ==========================================
# 42. CUSTOM RANGE FUNCTION
# ==========================================

# class myRange:
#     def __init__(self, start, stop, step=1):
#         self.start = start
#         self.stop = stop
#         self.step = step
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.start<self.stop:
#             value = self.start
#             self.start = self.start + self.step
#             return value
#         else:
#             raise StopIteration

# r = myRange(1,11,2)
# for i in r:
#     print(i)

# ==========================================
# 43. GENERATORs FUNCTION
# ==========================================

# normal way but slow and time consuming using return
# def fibo(n):
#     l=[]
#     a,b  = 0,1
#     for _ in range(n):
#         l.append(a)
#         a,b = b,a+b
#     return l

# n = 10
# print(fibo(n))

# generated function way fast and less time consuming using yield

# def fibo(n):
#     a,b = 0,1
#     while a<n :
#         yield a
#         a,b = b,a+b

# for i in fibo(10):
#     print(i)

# ==========================================
# 44. RETURN V/S YIELD
# ==========================================

# yield

# def mul():
#     yield 1
#     print("this is yield")  # it print after execution
#     yield 2

# a = mul()
# print(next(a))              # <- execute it and next time execute other value
# print(next(a))

# for i in mul():             # it need to print for loop
#     print(i)

# return

# def re(a):
#     return a,a
#     print("this is return") # ❌ it can't work after execution
#     return a                # ❌ it can't work after execution
# print(re(3))                # if value is change it give other value

# ==========================================
# 45. DECORATORS FUNCTIONS
# ==========================================

#example 1 :-

# def deco(func):
#     def fun():
#         print("**************")         # this function give style to decorated
#         func()
#         print("**************")
#     return fun

# @deco                           # @ under function are decorated and name are called the function
# def hello():
#     print("hello world")        #<- decorate this function
# hello()

# example 2 :-

# import time
# def timedeco(func):
#     def work():
#         start_time = time.time()
#         result = func()
#         end_time = time.time()
#         print(f"execution time {end_time-start_time:.5f}")
#         return result
#     return work
# @timedeco
# def base():
#     print("start execution")
#     time.sleep(2)

# print(base())

# ==========================================
# 46. EXCEPTION HANDELING
# ==========================================

# try:
#     num = 10
#     div = num/0

# except ZeroDivisionError as a:
#     print("error",a)

# except Exception as e:
#     print("error in the block",e)

# else:
#     print("no error found")

# finally:
#     print("finish the program")


# ==========================================
# 47. RAISE KEYWORD
# ==========================================
#creating custom error

# def divide(a,b):
#     if b==5:
#         raise ZeroDivisionError ("here you devide as 5 it come error")    # <-- custom error
#     return a/b  # it not work

# try:
#     result = divide(10,5)
#     print(result)
# except ZeroDivisionError as e:
#     print(e)

# ==========================================
# 48. CUSTOM EXCEPTION
# ==========================================

# class myerror(Exception):
#     def __init__(self,message):
#         self.message = message
#         super().__init__(self.message)   # <-- this is a custom exception below use it

# def get_age(age):
#     if age<0:
#         raise myerror("define correct age")
#     return age

# try:
#     get_age(-5)
# except myerror as e:
#     print(e)

# ==========================================
# 49. EXCEPTION CHANING
# ==========================================

# def divide(a,b):
#     try:
#         return a/b
#     except ZeroDivisionError as e:  
#         raise ValueError ("invalid value for division") from e

# try:
#     result = divide(10,0)
# except ValueError as e:
#     print(e)                # handled error
#     print(f"{e.__cause__}") # original error

# ==========================================
# 50. PRINT VS LOGGIN
# ==========================================

# import logging
# logging.basicConfig(level = logging.DEBUG)
# logger = logging.getLogger(" myapp ")
# logger.debug("this is debug message 10")
# logger.info("this is info message 20")
# logger.warning("this is warning message 30")
# logger.error("this is error message 40")
# logger.critical("this is critical message 50")


# import logging
# logging.basicConfig(
#     filename='test.log',
#     level = logging.DEBUG,
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
#     datefmt='%Y-%m-%d %H:%M:%S',
#     filemode='w'
# )
# logger = logging.getLogger("myapp")
# logger.debug("this is debug message 10")
# logger.info("this is info message 20")
# logger.warning("this is warning message 30")
# logger.error("this is error message 40")
# logger.critical("this is critical message 50")


# import logging
# logging.basicConfig(
#     filename='test.log',
#     level = logging.DEBUG,
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
#     datefmt='%Y-%m-%d %H:%M:%S',
#     filemode='w'
# )
# logger = logging.getLogger(__name__)
# def divide(a,b):
#     try:
#         return a/b
#     except ZeroDivisionError as e:  
#         logger.exception("this is zero devision error")

# result = divide(10,0)

# ==========================================
# 51. FILE HANDLING
# ==========================================

# f = open('example.txt','w')
# f.write("this is my files " ) 
# f.close()

# f = open('example.txt','a')
# f.write("this is append mode")
# f.close()

# f = open('example.txt','wb')
# f.write(b"this is binary mode")
# f.close()

# f = open('example.txt','w')
# lines = ("hello\n",'world\nripan' ) 
# f.writelines(lines)
# f.close()

# f = open('example.txt','r')
# # c = f.read()
# # c =f.readline()
# c = f.readlines()
# print(c)

# ==========================================
# 51. FILE HANDLING CONTEXT MANAGER
# ==========================================

# with open("example.txt",'w') as f:
#     f.write("I am human\n")   # <-- no need to write close()
#     f.write("Lust word is none\n")

# with open("example.txt",'r') as f:
#     data = f.read(1)
#     print(data)

# CREATING OWN CONTEXT MANEGER

# from contextlib import contextmanager

# @contextmanager
# def my(filename, mode):
#     file = open(filename, mode)
#     try:
#         yield file
#     finally:
#         file.close()

# with my('example.txt','w') as f:
#     f.write("this is my own context manager")


# ==========================================
# 52. HANDLING CSV & JSON FILE 
# ==========================================

# import csv

# data = [
#     ["name","age","city"],
#     ["prince",30,"bangalore"],
#     ["ripan",40,"khowai"]
# ]

# with open('example.csv','w',newline='') as file:
#     writer = csv.writer(file)
#     writer.writerows(data)

# with open("example.txt",'r') as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)


# import json

# data = {
#     'name':'ripan',
#     'age':21,
#     'city':'india'
# }
# with open('example.json','w') as file:
#     json.dump(data,file,indent=4)

# with open('example.json','r') as f:
#     data= json.load(f)
#     print(data)

# ==========================================
# 53. PICKLING & UNPICKLING 
# ==========================================

# import pickle

# data = {
#     'name':'ripan',
#     'age':21,
#     'city':'india'
# }

# d = {1,3,2,5,4,7,8,6,0,9} # <- also use this in data 

# with open('example.pkl','wb') as file:
#     pickle.dump(data,file)

# print(data)

# with open('example.pkl','rb') as file:
#     data = pickle.load(file)

# print(data)

# ==========================================
# 54. OS & PATHLIB MODULE METHODS
# ==========================================

# import os

# os.mkdir("new_directory")
# os.makedirs('new_directory/sub_dir')
# os.listdir('new_directory')
# os.rmdir('new_directory')
# os.removedirs('new_directory/sub_dir')
# os.rename('example.txt','example1.txt')


# import os

# folder = "new"
# subfolder = "subnew"
# filename = "file.txt"

# fullpath = os.path.join(folder,subfolder,filename)
# dir_path = os.path.dirname(fullpath)

# if not os.path.exists(dir_path):
#     os.makedirs(dir_path)
#     print(f"{dir_path}")

# if not os.path.isfile(fullpath):
#     with open(fullpath,'w') as file:
#         file.write("this is myfile.txt")
#         print(f"{fullpath}")

# ==========================================
# 55. FILE PERMISSION
# ==========================================

# import os
# import stat

# file_path = 'example1.txt'

# with open(file_path, 'w') as file:
#     file.write("this is a text file")

# os.chmod(file_path, stat.S_IREAD)
# print(f"file {file_path} has set only read only")

# os.chmod(file_path, stat.S_IWRITE)
# print(f"file {file_path} has set write only")

# ==========================================
# 56. MODULE, PACKAGE, & LIBRARY
# ==========================================

# Basic Import :-
# import math
# print(math.sqrt(16))

# import with alias :-
# import numpy as np
# print(np.array([1,2,3,4,5]))

# import spacific function or classes :-
# from math import sqrt
# print(sqrt(16))

# import Multiple functions or classes :-
# from math import sqrt,pi
# print(sqrt(16))
# print(pi)

# importall functions or classes from a module :-
# from math import *
# print(sqrt(16))

# import from a submodule or package :-
# from datetime import datetime
# print(datetime.now())

# ==========================================
# 58. CREATING OWN MODULES & PACKAGES
# ==========================================

# creating package in geomatry folder and module is math_utils file and use it in test.py

# ==========================================
# 59. CLASS, OBJECT, INIT & CONSTRUCTOR
# ==========================================

# class person:
#     #constructor
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
    
#     def get_name(self):
#         return self.name
    
#     def get_age(self):
#         return self.age

# obj = person("ripan",21)
# print(obj.get_name())
# print(obj.get_age())

# ==========================================
# 60. PARAMETERISED & NON-PARAMETERISED CONSTRUCTOR
# ==========================================

# class netf:
#     def __init__(self,mail,password,service,amount):
#         self.mail = mail
#         self.password = password
#         self.service = service
#         self.amount = amount

#         print(f"this is my mail {self.mail} and this is {self.password} and service {self.service} and amount is {self.amount} ")

# myaccount = netf("ripan@gmail.com",123,"paid",200)
# print(myaccount)

# ==========================================
# 61. INSTANCe & CLASS ATTRIBUTE
# ==========================================

# class movie:
#     new_show = "part1"

#     def __init__(self,mail,password):
#         self.mail = mail
#         self.password = password
#         self.service = "free"
#         self.amount = 0
    
#     def get_password(self):
#         return self.password

# my_acc = movie("ripan@gmail.com",123)
# print(my_acc.amount)        # <-- INSTANCE (access this using class & object)
# print(movie.new_show)      # <-- CLASS VARIABLE (only access inside class variable and call using class name no object)

# ==========================================
# 61. INSTANCE, CLASS, STATIC METHODS
# ==========================================

# class movie:
#     new_show = "part1"

#     def __init__(self,mail,password):
#         self.mail = mail
#         self.password = password
#         self.service = "free"
#         self.amount = 0
    
#     def get_password(self):     # <-- instance method
#         return self.password

#     @classmethod
#     def get_new_show(cls):      #<-- Class method
#         return cls.new_show

#     @classmethod
#     def get_new_show():
#         return movie.new_show

#     @classmethod
#     def set_new_show(cls,show_name):     #<-- update class value
#         cls.new_show = show_name

# my_acc = movie("ripan@gmail.com",123)
# print(my_acc.amount)        
# print(movie.new_show)         #<--instance call

# print(movie.get_new_show())     #<--class call
# movie.set_new_show("part2")     #<-- modifying class value
# print(my_acc.get_new_show())    #<-- it work but don't use professional

# class my_math:
#     @staticmethod             # <--Static method
#     def add(x,y):
#         return x+y
    
# print(my_math.add(1,3))       #<-- call static

# ==========================================
# 61. ENCAPSULATION PRIVATE & PROTECT
# ==========================================

# class car:
#     def __init__(self,make,model):
#         self._make = make                   # <-- protect🪬
#         self.__model = model                # <-- private🔒
    
#     def _display(self):                     # <-- protect🪬 
#         return "this si my car details" 

#     def _display_protect(self):             # <-- protect🪬 
#         return self._make
    
#     def _display_private(self):             # <-- private🔒
#         return self.__model
    
#     def __display_private_2_example(self):  # <-- private🔒
#         return self._make
    
# c = car(2020,"model2")
# print(c._display())
# print(c._display_protect())
# print(c._display_private())
# print(c._car__display_private_2_example())

# ==========================================
# 62. GETTER & SETTER METHODS
# ==========================================

# class car:
#     def __init__(self,make,model):
#         self.__make = make                   
#         self.__model = model                
    
#     def get_make(self):         # getter method for make
#         return self.__make
    
#     def get_model(self):        # getter method for model
#         return self.__model

#     def set_make(self,make):    # setter method for make
#         self.__make = make
    
#     def set_model(self,model):  # setter method for model
#         self.__model = model

# c = car(2020,"model4")
# print(c.get_make())
# print(c.get_model())
# c.set_make("2023")              # set value
# c.set_model("model x")          # set value
# print(c.get_make())
# print(c.get_model())

# ==========================================
# 62. PROPERTY DECORATOR
# ==========================================

# class car:
#     def __init__(self,make,model):
#         self.__make = make                   
#         self.__model = model
    
#     @property             # <-- use property decorator for getter
#     def make(self):
#         return self.__make
    
#     @make.setter          # <-- use property decorator for setter
#     def make(self,make):
#         self.__make = make

# c = car(2020,"model 3")

# print(c.make)
# c.make = 2021
# print(c.make)

# ==========================================
# 63. SINGLE INHERITANCE
# ==========================================

# class Animal:
#     def __init__(self,name):
#         self.name = name
    
#     def speak(self):
#         return f"{self.name} makes as sound"
    
# class Dog(Animal):
#     def dog_speak(self):
#         return f"{self.name} barks"
    
# D = Dog("dog")
# print(D.dog_speak())

# ==========================================
# 64. MULTIPLE INHERITANCE
# ==========================================
# example 1 :-
# class dog:
#     def first(self):
#         return "bow-bow"
    
# class cat:
#     def second(self):
#         return "meo-meo"
    
# class animal(dog,cat):
#     def check(self):
#         print(self.first(),self.second())
    
# c = animal()
# print(c.check())

# example 2 :-
# class dog:
#     def bark(self):
#         print("dog bow-bow")
    
# class cat:
#     def __init__(self,color):
#         self.color = color

# class animal(dog,cat):
#     def __init__(self,color):
#         cat.__init__(self,color)

#     def prani(self):
#         self.bark()
#         print(self.color)

# obj = animal("red")
# obj.prani()
# obj.bark()

# ==========================================
# 65. MULTILEVEL INHERITANCE
# ==========================================

# class animal:
#     def __init__(self,name):
#         self.name = name
    
#     def speak1(self):
#         return f"{self.name} make a sound"

# class dog(animal):
#     def speak2(self):
#         return f"{self.name} bark"

# class cat(dog):
#     def speak3(self):
#         return f"{self.name} meow"  

# cat = cat("meow") 
# print(cat.speak3())

# ==========================================
# 66. HIERARCHICAL INHERITANCE
# ==========================================

# class animal:
#     def __init__(self,name):
#         self.name = name
    
#     def speak(self):
#         return f"{self.name} make a sound"

# class dog(animal):
#     def speak1(self):
#         return f"{self.name} bow"

# class cat(animal):
#     def speak1(self):
#         return f"{self.name} meow"  

# cat = cat("meow") 
# print(cat.speak1())

# dog = dog("bow") 
# print(dog.speak1())

# ==========================================
# 67. METHOD OVERRIDING
# ==========================================

# class animal:
#     def __init__(self,name):
#         self.name = name
    
#     def speak(self):
#         return f"{self.name} make a sound"

# class dog(animal):
#     def speak(self):
#         return f"{self.name} bow"

# dog = dog("bow") 
# print(dog.speak())

# ==========================================
# 68. SUPER KEYWORD
# ==========================================
# example 1:-
# class animal:
#     def __init__(self,name):
#         self.name = name
    
#     def speak(self):
#         return f"{self.name} make a sound"

# class dog(animal):
#     def speak(self):
#         parent_super = super().speak()
#         return f"{self.name} and {parent_super}"

# dog = dog("tommy") 
# print(dog.speak())

# example 2:-
# class animal:
#     def __init__(self,name):
#         self.name = name

# class dog(animal):
#     def __init__(self,name,breed):
#         super().__init__(name)
#         self.breed = breed
    
#     def check(self):
#         print(f"{self.name} and {self.breed}")

# d = dog("tommy","gk")
# d.check()

# example 3:-
# class parent1:
#     def method(self):
#         print("method 1")

# class parent2:
#     def method(self):
#         print("method 2")

# class child(parent1,parent2):
#     def method(self):
#         super().method()
#         super(parent1,self).method()

# c = child()
# c.method()

# ==========================================
# 69. POLYMORPHISM
# ==========================================

# class Tiger:
#     def nature(self):
#         print("tiger is dengerious")
    
#     def color(self):
#         print("orange and strip")

# class Elephant:
#     def nature(self):
#         print("it is calm and harmless")

#     def color(self):
#         print("grayies black")

# t = Tiger()
# e = Elephant()

# t.color()
# e.color()

# ==========================================
# 70. ABSTRUCT METHODS AND CLASS
# ==========================================

# from abc import ABC, abstractmethod

# class shape(ABC):
#     def __init__(self,name):
#         self.name = name

#     @abstractmethod
#     def area(self):
#         pass

#     def describe(self):
#         return f"this is my describe of {self.name}"
    
# class Rectangle(shape):
#     def __init__(self,width,height):
#         super().__init__("rectangle")
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

# rec = Rectangle(3,4)
# print(rec.area())

# ==========================================
# 71. DUNDER METHOD & MAGIC METHOD
# ==========================================

# class person:
#     def __init__(self,name, age):   # <-- initialization value
#         self.name = name
#         self.age = age
#         print(f"{self.name} and {self.age}")

# p = person("ripan",12)


# class person:
#     def __init__(self,name, age):   
#         self.name = name
#         self.age = age
    
#     def __str__(self):
#         return f"{self.name} and {self.age}"

# p = person("ripan",12)
# print(p)


# class person:
#     def __init__(self,name, age):
#         self.name = name
#         self.age = age
    
#     def __repr__(self):                             # <-- use it to see what available in object 
#         return f"{self.name} age is {self.age}"

# p = person("ripan",12)
# print(p)                                            # because i print only object
# print(repr(p))                                      # also this way call


# from typing import Any
# class adder:
#     def __init__(self,initial_value):
#         self.initial_value = initial_value
    
#     def __call__(self,value):
#         return self.initial_value + value
    
# a = adder(5)
# print(a(10))

# class mylist:
#     def __init__(self,*args):
#         self.item = list(args)
    
#     def __len__(self):
#         return len(self.item)

# l = mylist(1,2,44,3)
# print(len(l))



# class countdown:
#     def __init__(self,start):
#         self.start = start
    
#     def __iter__(self):
#         self.current = self.start
#         return self

#     def __next__(self):
#         if self.current<=0:
#             raise StopIteration
#         self.current-=1
#         return self.current

# c = countdown(5)
# for i in c:
#     print(i)

# ==========================================
# 72. OPERATOR OVERLOADING
# ==========================================

# class test:
#     def __init__(self,a):
#         self.a = a
    
#     def __add__(self,other):
#         return self.a + other.a

# t1 = test(1)
# t2 = test(2)

# print(t1+t2)

