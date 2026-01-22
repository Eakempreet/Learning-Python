# # # Scope -> what variables do i have access to

# # # global scope
# # total = 100

# # # function scope
# # def some_func():
# #     result = 100  # this one
    
# # # print(result)  # will throw error
    
    
# # Scope rules

# # a = 1

# # def confusion():
# #     a = 5
# #     return a

# # print(a) # -> 1 not 5
# # print(confusion())  # ->> 5


# a = 1
# def parent():
#     a = 10
#     def confusion():
#         return a
#     return confusion()

# print(a) # -> 1 not 5
# print(parent())  # ->> 5

# # 1. Start with local scope
# # 2. parent local scope
# # 3. global
# # 4. build in python function




# print()
# print()
# print()
# print()



# total = 0

# def count(total):
#     total += 1
#     return total 
# print(count(count(count(total))))

# # def count():
# #     global total
# #     total += 1
# #     return total 

# # count()
# # count()
# # count()
# # print(count())

# # 1. Start with local scope
# # 2. parent local scope
# # 3. global
# # 4. build in python function



def outer():
    x = 'local'
    def inner():
        nonlocal x
        x = 'nonlocal'
        print("inner: ", x)
        
    inner()
    print("Outer: ", x)
    
    
outer()

# # 1. Start with local scope
# # 2. parent local scope
# # 3. global
# # 4. build in python function