# String Indexing and Slicing Examples

# "me me me"
#  01234567


selfish = "me me me"
print(selfish[0])
print(selfish)


# [start: stop: stepover]
"""
default start = 0
default stop = n + 1
default stepover = 1
"""


selfish = '01234567'
print(selfish[0: 8])
print(selfish[0: 8: 1])
print(selfish[0: 8: 2])
print(selfish[1:])
print(selfish[:5])
print(selfish[::1])
print(selfish[-2])
print(selfish[::-1])
print(selfish[::-2])



#Exercise

#Guess the output of each print statement before you click RUN!
python = 'I am PYHTON'

print(python[1:4])  
print(python[1:])
print(python[:])
print(python[1:100]) # will not throw any error 
print(python[-1])
print(python[-4])
print(python[:-3])
print(python[-3:])
print(python[::-1])