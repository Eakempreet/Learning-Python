# Multiple Inheritence

# Multiple inheritance is a feature in
# object-oriented programming where a
# class can inherit attributes and
# methods from more than one parent
# class.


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

    def check_arrows(self):
        print(f'Attacking with the arrows: {self.num_arrows}')

    def run(self):
        print("Ran really Fast")


class HybridBorg(Wizard, Archer):
    def __init__(self, name, power, num_arrows):
        Archer.__init__(self, name, num_arrows)
        Wizard.__init__(self, name, power)


wizard1 = Wizard("Merlin", 50)
archer1 = Archer("Robin", 30)
hb1 = HybridBorg("Borgie", 50, 100)

print(hb1.run())
print(hb1.check_arrows())
print(hb1.attack())
print(hb1.sign_in())
