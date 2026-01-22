# Higher order function(HOF)

def greet(func):  # higher order function
    func()       # accepts function as argument


def greet2():    # higher order function
    def func():
        return 5
    return func    # function returns a function. Eg. map()
    # reduce()
    # filter()
