# Formatted Strings Examples

name = "Eakem"
age = 21
print("Hey! " + name + ". You're " + str(age) + " year old")

# better way 
print(f'Hey there {name}. You\'re {age} years old')

# or
print("Hey there {}. You are {} years old.".format(name, age))
print("Hey there {}. You are {} years old.".format("Eakem", 22))
print("Hey there {0}. You are {1} years old.".format("Eakem", 22))
print("Hey there {1}. You are {0} years old.".format("Eakem", 22))

print("Hey there {new_name}. You are {new_age} years old.".format(new_name = "She", new_age = 20))


# Exercise


# 1 What would be the output of the below 4 print statements? 
#Try to answer these before you click RUN!

print("Hello {}, your balance is {}.".format("Cindy", 50))

print("Hello {0}, your balance is {1}.".format("Cindy", 50))

print("Hello {name}, your balance is {amount}.".format(name="Cindy", amount=50))

print("Hello {0}, your balance is {amount}.".format("Cindy", amount=50))

# 2 How would you write this using f-string? (Scroll down for answer)





















name = 'Cindy'
amount = 50
print(f"Hello {name}, your balance is {amount}.")



