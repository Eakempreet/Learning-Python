class PlayerCharacter:
    # Class object Attributes
    membership = True

    def __init__(self, name='Anonymous', age=19):
        if age > 18:   # or self.memebership
            self.name = name  # attributes/ properties
            self.age = age

    def shout(self):  # Method
        print(f'My name is {self.name}')
        return 'done'   # it means that method will return something else it would return None if not given return


player1 = PlayerCharacter('tom', 20)

# print(player1.shout())  # will giver error
print(player1.shout())
