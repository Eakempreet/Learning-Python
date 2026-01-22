# Decorators
# practical applications


# importing the time function to calculate the duration of a function that it runs
from time import time


def performance(func):
    def wrapper(*args, **kwargs):
        t1 = time()
        result = func(*args, **kwargs)
        t2 = time()
        print(f'Took: {t2-t1} s')
        return result
    return wrapper


@performance
def long_time():
    sum = 0
    for i in range(10000):
        sum += i


long_time()
