# Fibonacci series
from time import time


def performace(func):
    def wrapper(*args, **kwargs):
        t1 = time()
        result = func(*args, **kwargs)
        t2 = time()
        print(f'Time Taken: {t2-t1} sec')
        return result
    return wrapper


@performace
def feb(num):
    f0 = 0
    f1 = 1
    for i in range(num):
        yield f0
        temp = f0
        f0 = f1
        f1 = temp + f1


for x in feb(100):
    print(x)


@performace
def fib_list(num):
    fib = []
    f0 = 0
    f1 = 1
    for i in range(num):
        fib.append(f0)
        temp = f0
        f0 = f1
        f1 = temp + f1

    return fib


my_list = fib_list(100)
print(my_list)
