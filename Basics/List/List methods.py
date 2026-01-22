# Basic List Methods Examples

# # Build-in function

# basket = [1,2,3,4,5]

# print(len(basket))

# # # adding

# # # basket.insert(4, 100) # insert at specific index
# # # basket.append(100) #always do things in the original one 

# # basket.extend([101,100])
# # new_list = basket
# # print(new_list)


# # removing

# # new_list = basket.extend([101,100])
# # print(basket)
# # basket.pop()  # removes the last object
# # print(basket)
# # basket.pop(0)  # removes the first index object
# # print(basket)


# basket = [1,2,3,4,5]
# # new_list = basket.remove(4)
# # print(new_list)
# # print(basket)
# # new_list = basket.pop(4)
# # print(new_list)
# basket.clear()
# print(basket)


# Exercise List Methods
# SCROLL FOR ANSWERS!
# using this list,
basket = ["Banana", "Apples", "Oranges", "Blueberries"]

# 1. Remove the Banana from the list
print(basket.pop(0))
print(basket)
# 2. Remove "Blueberries" from the list.
print(basket.remove('Blueberries'))
print(basket)
# 3. Put "Kiwi" at the end of the list.
print(basket.append('Kiwi'))
print(basket)
# 4. Add "Apples" at the beginning of the list
print(basket.insert(0, "Apples"))
print(basket)
# 5. Count how many apples in the basket
print(basket.count("Apples"))
print(basket)
# 6. empty the basket
basket.clear()
print(basket)










# # 1. Remove the Banana from the list
# basket.remove('Banana')
# # 2. Remove "Blueberries" from the list.
# basket.remove('Blueberries')
# # 3. Put "Kiwi" at the end of the list.
# basket.append('Kiwi')
# # 4. Add "Apples" at the beginning of the list
# basket.insert(0, 'Apples')
# # 5. Count how many apples in the basket
# basket.count('Apples')
# # 6. empty the basket
# basket.clear()
# print(basket)
