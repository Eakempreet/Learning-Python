# Basic List Operations

# amazon_cart = ['notebooks',
#                'sunglasses',
#                'toys',
#                'grapes']

# # print(amazon_cart[0])
# # print(amazon_cart[1])

# # print(amazon_cart[0:3:1])
# # print(amazon_cart[::-1])

# amazon_cart[0] = 'laptop'
# print(amazon_cart)

# # new_cart = amazon_cart[0:3]
# # new_cart[0] = 'gum'

# print(amazon_cart[1:3])
# print(amazon_cart)

# new_cart = amazon_cart  # pointing the list to another list 
# new_cart[0] = 'chocolate'
# print(new_cart)
# print(amazon_cart)

# second_cart = amazon_cart[:] # this will copy the list 
# second_cart[0] = 'Iphone'
# print(second_cart)
# print(amazon_cart)



#What is the output of this code?
#Before you clikc RUN, guess the output of each print statement!
new_list = ['a', 'b', 'c']
print(new_list[1])  # --> b
print(new_list[-2])  # --> b
print(new_list[1:3]) # --> ['b', 'c']
new_list[0] = 'z'
print(new_list) # --> ['z', 'b', 'c']

my_list = [1,2,3]
bonus = my_list + [5]  #--> [1,2,3,5]
my_list[0] = 'z' # --> ['z',2,3]
print(my_list)  # --> ['z',2,3]
print(bonus)  #--> [1,2,3,5]




