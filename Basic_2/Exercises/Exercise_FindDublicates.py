# Exercises: Find Duplicates
# This file contains an exercise to find duplicates in a list.

# Example: Find duplicates in a list
numbers = [1, 2, 3, 4, 5, 2, 3, 6, 7, 8, 1]
duplicates = []
for num in numbers:
    if numbers.count(num) > 1 and num not in duplicates:
        duplicates.append(num)
print("Duplicates:", duplicates)