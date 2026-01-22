my_list = [5, 4, 3]


# square
print(list(map(lambda num: num*num, my_list)))

# List sorting
# sort on the basis of second value of each item
a = [(0, 2), (4, 3), (10, -1), (9, 9)]

a.sort()  # sorting on the basis of first item
print(a)


a.sort(key=lambda x: x[1])
print(a)
