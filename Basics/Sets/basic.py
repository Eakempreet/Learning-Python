# Basic Set Operations

# #set
# my_set = {1,2,3,4,5,6,6}   # {1,2,3,4,5,6}

# print(my_set)
# print()
# my_set.add(100)
# my_set.add(2)
# print(my_set)


# my_list = [1,2,3,4,5,6,6,6,6]
# print(set(my_list))


my_set = {1,2,3,4,5,6,6}
print(1 in my_set)
print(len(my_set))

new_set = my_set.copy()
my_set.clear()
print(new_set)
print(my_set)