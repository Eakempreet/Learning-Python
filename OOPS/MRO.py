# Method Resolution Order = MRO

class A:
    num = 10


class B(A):
    pass


class C(A):
    num = 1


class D(B, C):
    pass


print(D.mro())
print(D.num)  # 1

#     A
#   /   \
# /       \
# B        C
# \        /
#  \      /
#      D       D --> B --> C --> A
