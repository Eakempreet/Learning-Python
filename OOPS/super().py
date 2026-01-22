class User(object):
    def __init__(self, email):
        self.email = email

    def sign_in(self):
        print("Logged in")


class Wizard(User):   # parent class user passed to child class wizard

    def __init__(self, name, power, email):
        # User.__init__(self, email) OR
        super().__init__(email)
        self.name = name
        self.power = power

    def attack(self):
        User.attack(self)
        print(f'Attacking with the power of {self.power}')


wizard1 = Wizard("Merlin", 50, "merlin@gmail.com")

# wizard1.sign_in()
# print(wizard1.email)


# Introspection
# list all the methods and attributes for current object availabe
print(dir(wizard1))
