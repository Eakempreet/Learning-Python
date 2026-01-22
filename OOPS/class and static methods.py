class PlayerCharacter:
    # Class object Attributes
    membership = True

    def __init__(self, name, age):
        self.name = name  # attributes/ properties
        self.age = age

    def shout(self):  # Instance Method
        print(f'My name is {self.name}')

    @classmethod
    def adding_things(cls, num1, num2):  # Class Method
        # Creates a new object with name='Teddy' and age=num1+num2
        return cls('Teddy', num1 + num2)

    @staticmethod
    def adding_things2(num1, num2):  # Static Method
        # Just adds two numbers, no interaction with the class
        return num1 + num2


# Using the class method
player3 = PlayerCharacter.adding_things(2, 3)
print(player3.age)  # Output: 5

# Using the static method
result = PlayerCharacter.adding_things2(2, 3)
print(result)  # Output: 5
