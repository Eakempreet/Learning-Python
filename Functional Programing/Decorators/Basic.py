# Decorator


def my_decorator(func):   # HOF
    def wrap_func():
        print('*******')
        func()
        print('*******')
    return wrap_func

# @ -> represent a decorator


@my_decorator
def hello():
    print("Hello")
# using decorator on hello
# a = my_decorator(hello)  # a = wrap function as the my_decorator gives as the return
# or
# my_decorator(hello)() --> wrap_func()


@my_decorator
def bye():
    print('see ya later')
# using decorator on bye
# b = my_decorator(hello)


hello()
bye()
