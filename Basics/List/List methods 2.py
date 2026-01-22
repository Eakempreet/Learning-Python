# Advanced List Methods Examples

# basket = ['x','a', 'b', 'c', 'd', 'e', 'd']

# # print(basket.index('b'))
# # print(basket.index('b', 0, 3))
# # print('d' in basket)
# # print('x' in basket)
# # print('i' in "Hello i bye")
# # print(basket.count('d'))

# basket.sort()  # change original
# print(basket)

# # or

# print(sorted(basket))  # produces the new list 
# print(basket)

# new_list = basket.copy()
# print(new_list)

# basket.reverse()
# print(basket)



#fix this code so that it prints a sorted list of all of our friends (alphabetical). Scroll to see answer
friends = ['Simon', 'Patty', 'Joy', 'Carrie', 'Amira', 'Chu']

new_friend = ['Stanley']
friends.extend(new_friend)
friends.sort()
print(friends)













































# Solution: (keep in mind there are multiple ways to do this, so your answer may vary. As long as it works that's all that matters!)
# friends.extend(new_friend)
# print(sorted(friends))


