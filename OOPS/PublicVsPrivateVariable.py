class PlayerCharacter:
    def __init__(self, name, age):
        self._name = name  # attributes/ properties
        # '_' before the variable name says that its an private variable do not change it
        self._age = age

    def run(self):  # Method
        print('Run')

    def speak(self):
        print(f'My name is {self._name} and i am {self._age} years old')


player1 = PlayerCharacter('Eakem', 22)
player1.speak()   # here speak is abstracted
