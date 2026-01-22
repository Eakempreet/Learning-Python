# Password Checker Exercise

username = input("Enter your username: ")
password = input("Enter the password: ")
pass_len = len(password)

print(f'{username}, your password {'*' * pass_len} is {pass_len} characters long.')
