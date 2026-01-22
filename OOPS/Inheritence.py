# Inheritence

'''
Inheritance is a concept in Object-Oriented
Programming (OOP) where a class 
(called the child class) can inherit 
the properties and methods of another 
class (called the parent class). 
This helps in code reuse and allows us
to build relationships between classes.
'''


class User:
    def sign_in(self):
        print("Logged in")


class Wizard(User):   # parent class user passed to child class wizard
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def attack(self):
        print(f'Attacking with the power of {self.power}')


class Archer(User):   # parent class user passed to child class wizard
    def __init__(self, name, num_arrows):
        self.name = name
        self.num_arrows = num_arrows

    def attack(self):
        print(f'Attacking with the arrows: {self.num_arrows}')


wizard1 = Wizard("Merlin", 50)
archer1 = Archer("Robin", 100)

print(wizard1.sign_in())  # Inhertited the method of parent class
print(archer1.sign_in())

wizard1.attack()
archer1.attack()

print(isinstance(wizard1, Wizard))
print(isinstance(wizard1, User))
print(isinstance(wizard1, object))  # object is the base class
