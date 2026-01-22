# Printing num form 1 to 5

# def print_num(num):
#     for i in range(num):
#         yield i + 1


# for i in print_num(5):
#     print(i)


# infinitie sequence of even number


# def even():
#     n = 0
#     while True:
#         yield n
#         n += 2


# gen = even()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))


# Generator for Chunked Data

# def splitting(data, chunk_size):
#     start = 0
#     while start < len(data):
#         end = start + chunk_size
#         yield data[start: end]
#         start += chunk_size


# data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13,
#         14, 15, 16, 17, 18, 19, 20]
# chunk_size = 5

# split = splitting(data, chunk_size)

# for i in split:
#     print(i)


# # Prime Numbers Generator

# def is_Prime(num):
#     if num < 2:
#         return False
#     for i in range(2, int(num ** 0.5)+1):
#         if num % i == 0:
#             return False
#     return True


# def gen_Prime():
#     num = 2
#     while True:
#         if is_Prime(num):
#             yield num
#             num += 1
#         else:
#             num += 1


# prime = gen_Prime()
# print(next(prime))
# print(next(prime))
# print(next(prime))
# print(next(prime))
# print(next(prime))
# print(next(prime))
# print(next(prime))
# print(next(prime))
# print(next(prime))
# print(next(prime))


# # Generator Pipeline

# def number():
#     for i in range(21):
#         yield i+1


# def is_odd():
#     for i in number():
#         if i % 2 == 0:
#             yield i


# def square():
#     for num in is_odd():
#         yield num * num


# for i in square():
#     print(i)


# # Nested Generators

# def cube():
#     def number():
#         for i in range(10):
#             yield i + 1

#     for num in number():
#         yield num ** 3


# for i in cube():
#     print(i)


# # sqaure even number

# # def sqaure():
# #     def number():
# #         for i in range(1, 21):
# #             yield i

# #     def is_even():
# #         for i in number():
# #             if i % 2 == 0:
# #                 yield i

# #     for i in is_even():
# #         yield i ** 2

# sqaure = (x**2 for x in range(1, 21) if x % 2 == 0)

# for i in sqaure:
#     print(i)

# print(type(sqaure))  # <class 'generator'>


cube = (x**3 for x in range(1, 31) if x % 2 != 0)


sum = 0
for i in cube:
    sum += i

print(f'Sum = {sum}')
