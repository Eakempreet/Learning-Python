class Toy():
    def __init__(self, color, age):
        self.color = color
        self.age = age
        self.my_dict = {
            'name': "yoyo",
            'has_pets': False
        }

    def __str__(self):              # allow to use str method
        return f'{self.color}'

    def __len__(self):  # allow to use len method
        return 5

    def __del__(self):    # usually delete but here just printing
        print('Deleted')

    def __call__(self):   # can be use to call the obejct like action_figure()
        return ('Yes!')

    def __getitem__(self, i):
        return self.my_dict[i]

    def __eq__(self, other):
        return self.color == other.color and self.age == other.age

    def __add__(self, other):
        return self.age + other.age

    def __repr__(self):
        return f'Toy (Colour = {self.color}, Age = {self.age})'


action_figure1 = Toy("red", 2)
action_figure2 = Toy("Yellow", 5)

print(action_figure1.__str__())  # <__main__.Toy object at 0x000001F4940AC6E0>
print(str(action_figure1))  # same as above
# so len() works differently for action_figure object
print(len(action_figure1))

# del action_figure   # it prints but also deleted this object
print(action_figure1())

print(action_figure1['name'])  # used by __getitem__
print()

print(action_figure1 == action_figure2)
print(action_figure1 + action_figure2)
print(repr(action_figure1))
