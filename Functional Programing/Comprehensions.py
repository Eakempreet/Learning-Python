# comprehensions
# for list , dictionaries, sets
# param for param in iterable

# List comprehension
my_list = [char for char in "Hello"]
my_list_2 = [num for num in range(0, 100)]
my_list_3 = [num*2 for num in range(0, 100)]
my_list_4 = [num**2 for num in range(0, 100) if num % 2 == 0]

# for char in "hello":
#     my_list.append(char)

# print(my_list)
# print(my_list_4)
# print()


# Set comprehension

my_set = {char for char in "Hello"}
my_set_2 = {num for num in range(0, 100)}
my_set_3 = {num**2 for num in range(0, 100) if num % 2 == 0}


# print(my_set)
# print(my_set_2)
# print(my_set_3)

# print()


# dictionary comprehension
simple_dict = {
    'a': 1,
    'b': 2
}
my_dict = {key: value**2 for key, value in simple_dict.items()}
my_dict1 = {k: v**2 for k, v in simple_dict.items() if v % 2 == 0}

my_dict_3 = {num: num*2 for num in [1, 2, 3, 4]}

print(my_dict_3)
