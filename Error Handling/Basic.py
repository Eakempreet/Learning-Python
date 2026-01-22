# Error Handling Examples

# Syntax Error Example:
# def hoohoo()
#     pass  # Missing colon will raise a SyntaxError

# Name Error Example:
# def hoohoo():
#     1 + name  # Using an undefined variable will raise a NameError

# hoohoo()

# Index Error Example:
# def hoohoo():
#     li = [1, 2, 3]
#     print(li[5])  # Accessing an out-of-range index will raise an IndexError

# hoohoo()

# Key Error Example:
# def hoohoo():
#     di = {'a': 1}
#     print(di['b'])  # Accessing a non-existent key will raise a KeyError

# hoohoo()

# Zero Division Error Example:
# def hoohoo():
#     return 5 / 0  # Dividing by zero will raise a ZeroDivisionError

# hoohoo()
