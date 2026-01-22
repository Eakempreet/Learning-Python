# Loops: Break, Continue, and Pass
# This file contains examples of how to use break, continue, and pass statements in loops.

# Example of break
print("Example of break:")
for i in range(5):
    if i == 3:
        break
    print(i)

# Example of continue
print("\nExample of continue:")
for i in range(5):
    if i == 3:
        continue
    print(i)


# Example of pass
print("\nExample of pass:")
for i in range(5):
    if i == 3:
        pass  # Does nothing, just a placeholder
    print(i)
