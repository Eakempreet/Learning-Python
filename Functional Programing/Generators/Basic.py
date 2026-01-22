# Generators
'''
A generator in Python is a 
special type of function
that produces a sequence
of values one at a time,

instead of returning them
all at once. This is useful 
when you don’t want to  
store all the values in 
memory at the same time.
'''

'''
Instead of return, a generator
uses the yield keyword to produce a value.
'''

# When yield is used,
# the function pauses and remembers
# its state, so it can continue
# from where it left off.

# Eg. range()

# list is iterable
# it has __iter__ dunder in it

# def make_list(num):
#     result = []
#     for i in range(num):
#         result.append(i*2)
#     return result

# my_list = make_list(100)
# print(my_list)  # generates the all list and
# uses alot of memory

# generators are iterable


def generator_fucntion(num):
    for i in range(num):
        yield i


for item in generator_fucntion(1000):
    print(item)
