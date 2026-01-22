# How generators work


# creating our own for loop


def sepcial_for(iterable):
    iterator = iter(iterable)  # iter allows to use next() on iterable
    while True:
        try:
            print(iterator)
            print(next(iterator)*2)
        except StopIteration:
            break


# sepcial_for([1, 2, 3, 4])

# creating our own range()
class MyGen:
    current = 0

    def __init__(self, first, last):
        self.first = first
        self.last = last

    def __iter__(self):
        return self

    def __next__(self):
        if MyGen.current < self.last:
            num = MyGen.current
            MyGen.current += 1
            return num
        raise StopIteration


gen = MyGen(0, 100)
for i in gen:
    print(i)
