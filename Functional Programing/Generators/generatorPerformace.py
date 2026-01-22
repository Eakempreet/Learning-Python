from time import time


def performance(func):
    def wrapper(*args, **kwargs):
        t1 = time()
        result = func(*args, **kwargs)
        t2 = time()
        print(f'Time: {t2-t1} sec')
        return result
    return wrapper


@performance
def long_func():
    for i in range(1000000):
        i*5


@performance
def long_func2():
    for i in list(range(1000000)):  # here list is created and then operation is perfomed on it
        i*5


long_func()
long_func2()
