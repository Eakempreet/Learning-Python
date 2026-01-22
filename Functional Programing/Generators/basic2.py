# geneators

def generator_fucntion(num):
    for i in range(num):
        yield i*2


g = generator_fucntion(100)
print(g)  # <generator object generator_fucntion at 0x0000015A59019150>
print(next(g))  # first: 0
print(next(g))  # second: 2
print(next(g))  # third time: 4
# now remembers that i is now 3
# when when i run again
print(next(g))  # i==3 and 3*2=6

# g will run as long the iteration so
# if StopIteration will be thrown
