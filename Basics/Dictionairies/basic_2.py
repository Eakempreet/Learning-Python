# Dictionary Key Constraints Example

my_dict = {
    '123' : [1,2,3],
    True : 'Hello',
    '123' : 'hello'
}

print(my_dict['123'])

# key cannot be list that is immutable
# int float str tuple bool
# key should be always UNIQUE
