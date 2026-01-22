# Operators: is vs ==
# This file explains the difference between 'is' and '==' in Python.

# Example of '==' (value equality)
x = [1, 2, 3]
y = [1, 2, 3]
print(x == y)  # True, because the values are the same

# Example of 'is' (reference equality)
print(x is y)  # False, because they are different objects in memory

# Example where 'is' works for small integers (cached by Python)
a = 10
b = 10
print(a is b)  # True