# decorators
'''
A decorator in Python
is a special function 
that allows you to add
extra functionality to
another function or 
method without changing
its code. Think of it as
"wrapping" a function
to modify or extend 
its behavior.
'''

# function = first class citizens = can be passed as variables


def hello():
    print("Hello")


# greet = hello()
# print(greet)

greet = hello  # address
del hello
# but greet points to the function functioanlity

print(greet())
