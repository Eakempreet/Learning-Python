# Loops: Advanced While Loops
# This file contains advanced examples of while loops in Python.

# Example of an infinite loop with break
while True:
    response = input("Say something: ")
    if response.lower() == "bye":
        print("Goodbye!")
        break