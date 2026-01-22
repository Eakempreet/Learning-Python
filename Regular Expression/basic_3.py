import re

email = re.compile(r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)")

string = "hellloo234@gmail.com"

a = email.search(string)
print(a.group())