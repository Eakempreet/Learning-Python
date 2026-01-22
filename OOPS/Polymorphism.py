# Polymorphism

'''
Polymorphism means "many
forms". It allows the same
method name to do different
things depending on the object
that is calling it.
'''


class User:
    def sign_in(self):
        print("Logged in")

    def attack(self):
        print("Do nothing")


class Wizard(User):   # parent class user passed to child class wizard
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def attack(self):
        User.attack(self)
        print(f'Attacking with the power of {self.power}')


class Archer(User):   # parent class user passed to child class wizard
    def __init__(self, name, num_arrows):
        self.name = name
        self.num_arrows = num_arrows

    def attack(self):
        print(f'Attacking with the arrows: {self.num_arrows}')


wizard1 = Wizard("Merlin", 50)
archer1 = Archer("Robin", 30)

print(wizard1.attack())

for char in [wizard1, archer1]:
    char.attack()

# def player_attack(char):
#     char.attack()

# player_attack(wizard1)
# player_attack(archer1)
