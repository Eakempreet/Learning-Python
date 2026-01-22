# Encapsulation
'''
Encapsulation is the process of bundling data (attributes)
and methods (functions) that operate on that data into a 
single unit, typically a class. It also restricts direct
access to some of the object's components to protect the
data and ensure controlled access.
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
player1.speak()
