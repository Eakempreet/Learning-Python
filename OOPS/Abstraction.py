# Abstraction

'''
Abstraction is the process of hiding 
the internal details of how something 
works and showing only the essential
features to the user. It focuses on
what an object does rather than how 
it does it.
'''


class PlayerCharacter:
    def __init__(self, name, age):
        self.name = name  # attributes/ properties
        self.age = age

    def run(self):  # Method
        print('Run')

    def speak(self):
        print(f'My name is {self.name} and i am {self.age} years old')


player1 = PlayerCharacter('Eakem', 22)
player1.speak()   # here speak is abstracted

print((1, 2, 3, 1).count(1))  # count method is abstracted
print(len((1, 2, 3, 4)))  # len func is abstracted
