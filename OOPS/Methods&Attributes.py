class PlayerCharacter:
    # Class object Attributes
    membership = True

    def __init__(self, name, age):
        if PlayerCharacter.membership:   # or self.memebership
            self.name = name  # attributes/ properties
            self.age = age

    def shout(self):  # Method
        print(f'My name is {self.name}')
        return 'done'   # it means that method will return something else it would return None if not given return

    def run(self, hello):
        print(f'{self.name} is running. {hello}')


player1 = PlayerCharacter('Eakem', 22)
player2 = PlayerCharacter('meme', 30)
player1.attack = 50

print(player2.membership)
print(player1.membership)
print(player1.name)
print(player1.shout())
print(player2.run('help'))
