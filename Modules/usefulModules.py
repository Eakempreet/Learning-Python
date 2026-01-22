# 1. Collections

from collections import Counter, defaultdict, OrderedDict
#                       class,   function,    class

# li = [1, 2, 3, 4, 5, 6, 7, 7]
# print(Counter(li))  # counter object in dict to count item

# sentence = 'blash blah blah thinking about Python'
# print(Counter(sentence))


# dictionary = defaultdict(lambda: 'does not exist', {
#     'a':  1,
#     'b': 2
# })

# print(dictionary['a'])
# print(dictionary['c'])  # c does not exist but now it will not give a error
# # instead will have a default value


# ordered dictionary

d = OrderedDict()

d['a'] = 1
d['b'] = 2


d2 = OrderedDict()
# d2['a'] = 1
# d2['b'] = 2 # same order as put in dict

d2['b'] = 2
d2['a'] = 1  # different ordered than previous dict


print(d2 == d)

d3 = {'a': 1,
      'b': 2}

d4 = {'b': 2,
      'a': 1}
print(d3 == d4)
