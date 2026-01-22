# def say_hello(name):
#     print(f'Hello {name}')


# name = input("May i know you name?: ")    
# say_hello(name)

# DRY
def say_hello(name, emoji):
    print(f'Heyy {name} {emoji}')
    
say_hello('Eakem', '😎')
say_hello("Timmy")