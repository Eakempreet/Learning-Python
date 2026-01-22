# DRY
#  default Parameters
def say_hello(name = 'Darth Varder', emoji = '😊'):
    print(f'Heyy {name} {emoji}')
 
 
# Arguments   // postional argumets
say_hello('Eakem', '😎')
say_hello()
say_hello("Timmy")



# keyward argumenmts

say_hello(emoji = '☠️', name = 'Bitch')