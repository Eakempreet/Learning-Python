# import utility

# # <module 'utility' from 'd:\\Eakem\\Learning Python\\Modules\\utility.py'>
# print(utility)
# # when we imported it a pycache folder is created
# # it will store the complied code for utility module

# print(utility.divide(2, 3))


import utility
# here shopping folder is pakage that is collection of modules
import shopping.shopping_cart


print(shopping.shopping_cart)  # will give the module path as location
print(shopping.shopping_cart.buy('Play Station'))
