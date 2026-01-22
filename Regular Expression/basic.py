import re

# """
# REGEX BASICS - Understanding search(), findall(), match(), fullmatch()

# Think of regex like Ctrl+F with superpowers!
# """

# # ===== EXAMPLE 1: Basic Pattern Matching =====
# print("===== EXAMPLE 1: Finding 'this' =====")
# pattern = re.compile('this')
# string = "search this inside of this text please"

# # 1. search() - Find FIRST match ANYWHERE
# a = pattern.search(string)
# print(f"search(): {a.group()}")  # Output: this (finds first one)
# print(f"Position: {a.span()}")   # Shows where it was found

# # 2. findall() - Find ALL matches
# b = pattern.findall(string)
# print(f"findall(): {b}")  # Output: ['this', 'this'] (finds both)

# # 3. fullmatch() - ENTIRE string must match exactly
# c = pattern.fullmatch(string)
# print(f"fullmatch(): {c}")  # Output: None (because string has extra words)

# # Test fullmatch with exact string
# exact = "this"
# c_exact = pattern.fullmatch(exact)
# print(f"fullmatch() with 'this': {c_exact.group()}")  # Works! Exact match

# # 4. match() - Must START with pattern
# d = pattern.match(string)
# print(f"match(): {d}")  # Output: None (string starts with 'search', not 'this')

# # Test match with string that starts with 'this'
# starts_with = "this is a sentence"
# d_start = pattern.match(starts_with)
# print(f"match() with 'this is...': {d_start.group()}")  # Works! Starts with 'this'


# # ===== EXAMPLE 2: Real Life - Finding Phone Numbers =====
# print("\n===== EXAMPLE 2: Finding Phone Numbers =====")
# text = "Call me at 9876543210 or 8765432109. My landline is 011-1234567"

# # \d means "any digit" (0-9)
# # {10} means "exactly 10 times"
# # So \d{10} = "10 digits in a row" = Indian mobile number
# phone_pattern = re.compile(r'\d{10}')

# # Find first mobile number
# first_mobile = phone_pattern.search(text)
# print(f"First mobile: {first_mobile.group()}")  # Output: 9876543210

# # Find all mobile numbers
# all_mobiles = phone_pattern.findall(text)
# print(f"All mobiles: {all_mobiles}")  # Output: ['9876543210', '8765432109']


# # ===== EXAMPLE 3: Finding Emails =====
# print("\n===== EXAMPLE 3: Finding Emails =====")
# email_text = "Contact: john@example.com or support@company.co.in"

# # Simple email pattern: word characters, @, word characters, dot, word characters
# # \w+ = one or more word characters (letters, digits, underscore)
# # @ = literal @ symbol
# # \. = literal dot (escaped because . has special meaning in regex)
# email_pattern = re.compile(r'\w+@\w+\.\w+')

# emails = email_pattern.findall(email_text)
# print(f"Emails found: {emails}")


# # ===== QUICK REFERENCE =====
# print("\n===== QUICK REFERENCE =====")
# print("search()    → Find FIRST match ANYWHERE")
# print("findall()   → Find ALL matches, return as list")
# print("match()     → Must START with pattern")
# print("fullmatch() → ENTIRE string must be exactly the pattern")


# # ===== PRACTICE EXERCISE =====
# print("\n===== YOUR TURN: PRACTICE EXERCISE =====")
# print("Complete the exercises below:\n")

# Exercise 1: Find the first price in rupees
exercise_text = "Product costs Rs 1299 and shipping is Rs 150"
# TODO: Write a pattern to find numbers (hint: use \d+)
price_pattern = re.compile(r'\d+')
result = price_pattern.search(exercise_text)
print(f"Exercise 1 - First price: {result.group()}")




# Exercise 2: Find ALL numbers in the text
numbers_text = "Order 12345 has 3 items costing Rs 999 each"
# TODO: Find all numbers using findall()
number_pattern = re.compile(r'\d+')
all_numbers = number_pattern.findall(numbers_text)
print(f"Exercise 2 - All numbers: {all_numbers}")

# Exercise 3: Check if string STARTS with 'Hello'
greeting = "Hello, welcome to Python!"
# TODO: Use match() to check if it starts with 'Hello'
hello_pattern = re.compile('Hello')
starts_hello = hello_pattern.match(greeting)
print(f"Exercise 3 - Starts with Hello: {starts_hello.group() if starts_hello else 'No'}")

# Exercise 4: Find Indian mobile numbers (10 digits starting with 6-9)
contact_text = "Mobile: 9876543210, Landline: 011-12345678, Emergency: 100"
# TODO: Pattern for 10 digits starting with 6, 7, 8, or 9
# Hint: [6-9] means "one digit from 6 to 9"
mobile_pattern = re.compile(r'[6-9]\d{9}')
mobiles = mobile_pattern.findall(contact_text)  # Changed to findall
print(f"Exercise 4 - Valid mobiles: {mobiles}")

# print("\n💡 Uncomment the TODO lines and fill in the blanks to complete exercises!")
# print("💡 Hints: Use 'search' to find first, 'findall' to find all")