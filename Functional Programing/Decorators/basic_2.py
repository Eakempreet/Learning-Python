# def my_decorator(func):   # HOF
#     def wrap_func(x, y):
#         print('*******')
#         func(x, y)
#         print('*******')
#     return wrap_func
# we have to update the numvber of variables each time so using


# Decorator pattern
def my_decorator(func):   # HOF
    def wrap_func(*args, **kwargs):
        print('*******')
        func(*args, **kwargs)
        print('*******')
    return wrap_func


@my_decorator
def hello(greeting, emoji=':('):
    print(greeting, emoji)


@my_decorator
def bye():
    print('see ya later')


hello('hi', '😊')
hello('hi')
# a = my_decorator(hello)
# a = wrap_func('hi')
