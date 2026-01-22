# *args and **kwargs  -> keywords args

# def super_func(*args):  # can accept any number of positional arguments
#     print(args)
#     return sum(args)

# print(super_func(1,2,3,4,5,6,7,8,9,10))




def super_func(*args, **kwargs):  # can accept any number of positional arguments
    print(kwargs)
    print(args)
    total = 0
    for items in kwargs.values():
        total += items
        
    return sum(args) + total

print(super_func(1,2,3,4,5,6,7,8,9,10, num1 =5, num2 = 10))



# rule : param, *args, default args, **kwargs
# def super(name *args, age = 21, **kwargs)