import re

# using regex101.com

pattern = re.compile(r"([a-zA-Z]).([a])")

string = "search this inside of this text please"

a = pattern.fullmatch(string)
print(a)

b = pattern.search(string)
print(b.group())
print(b.group(1))
print(b.group(2))
