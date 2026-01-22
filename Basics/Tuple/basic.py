# Tuple Basics Examples

my_tuple = (1, 2, 3, 4, 5)

print(my_tuple[1])  # can acces but not upade
print(5 in my_tuple)


new_tuple = my_tuple[1:2]
print(new_tuple)

a,b,z, *other = my_tuple

print(a)
print(b)
print(z)
print(other)