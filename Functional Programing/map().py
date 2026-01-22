# map, filter, zip and reduce


# def multiply_by2(li):
#     new_list = []
#     for i in li:
#         new_list.append(i*2)

#     return new_list
# since we no longer need a new list


def multiply_by2(item):
    return item * 2


my_list = [1, 2, 3]
print(map(multiply_by2, my_list))  # <map object at 0x000002C01921ED40>

print(list(map(multiply_by2, [1, 2, 3])))  # 'int' object is not iterable
print(my_list)  # so it creates the copy of result

# print(multiply_by2([1, 2, 3]))
