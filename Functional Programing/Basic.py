# Functional Programming: Solving problems using only functions

# What is a Pure Function?
# A pure function is a function that:
# 1. Always gives the same output for the same input.
# 2. Does not change anything outside itself (no side effects).

# Example of a Pure Function
def multiply(a, b):
    # This function takes two inputs and returns their product.
    # It does not modify any external variables or states.
    return a * b


# Example Usage
result = multiply(3, 4)  # Output: 12
print(f"The result of multiplication is: {result}")

# Another Example of a Pure Function


def is_even(number):
    # This function checks if a number is even.
    # It does not modify any external variables or states.
    return number % 2 == 0


# Example Usage
number = 10
print(f"Is {number} even? {is_even(number)}")  # Output: True

# Why Use Pure Functions?
# - They are predictable and always produce the same result for the same input.
# - They are easier to test and debug because they do not depend on external states.
# - They make your code cleaner and more reusable.
