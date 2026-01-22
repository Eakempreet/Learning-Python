# filter()


my_list = [1, 2, 3, 4, 5, 6]


def multiply_by2(item):
    return item * 2


def only_odd(num):
    return num % 2 != 0


print(list(filter(only_odd, my_list)))
print(my_list)
