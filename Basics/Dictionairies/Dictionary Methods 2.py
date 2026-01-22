# Dictionary Methods Examples (Part 2)

# user = {
#     'basket' : [1,2,3],
#     'greet' : 'hello',
#     'age' : 20
# }

# print('basket' in user)
# print('size' in user)
# print()

# print('age' in user.keys())
# print('hello' in user.values())
# print()

# print(user.items()) # gives tuple



# user = {
#     'basket' : [1,2,3],
#     'greet' : 'hello',
#     'age' : 20
# }

# # print(user.clear()) # or --> user.clear() then print(user)

# user2 = user.copy()
# print(user)
# print(user.clear())
# print(user2)


# user = {
#     'basket' : [1,2,3],
#     'greet' : 'hello',
#     'age' : 20
# }

# print(user.pop('age'))
# print(user)
# print(user.popitem())
# print(user)


user = {
    'basket' : [1,2,3],
    'greet' : 'hello',
    'age' : 20
}

print(user.update({'age' : 30}))

print(user)
print(user.update({'gender' : 'male'}))
print(user)






# Exercise Dictionary Methods
# Scroll to see answers.

# 1 Create a user profile for your new game.
# This user profile will be stored in a dictionary with keys: 'age', 'username', 'weapons', 'is_active' and 'clan'
user = {
    'age' : 21,
    'username' : 'Natdash',
    'weapons' : [1,2,3],
    
}
# 2 iterate and print all the keys in the above user.

# 3 Add a new weapon to your user

# 4 Add a new key to include 'is_banned'. Set it to false

# 5 Ban the user by setting the previous key to True

# 6 create a new user2 my copying the previous user and update the age value and username value.


















# #ANSWERS BELOW:

# # 1 Create a user profile for your new game.
# # This user profile will be stored in a dictionary with keys: 'age', 'username', 'weapons', 'is_active' and 'clan'
# user_profile = {
#     'age': 0,
#     'username': ' ',
#     'weapons': None,
#     'is_active': False,
#     'clan': None
# }

# # 2 iterate and print all the keys in the above user.
# print(user_profile.keys())

# # 3 Add a new weapon to your user
# user_profile['weapons'] = 'Katana'

# # 4 Add a new key to include 'is_banned'. Set it to false
# user_profile.update({'is_banned': False})

# # 5 Ban the user by setting the previous key to True
# user_profile['is_banned'] = True

# # 6 create a new user2 my copying the previous user and update the age value and username value.
# user2 = user_profile.copy()
# user2.update({'age': 50, 'username': 'User2'})
# print(user_profile)
# print(user2)
