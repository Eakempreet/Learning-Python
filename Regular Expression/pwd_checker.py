import re

pwd_checker = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,20}$"
    )

while True:
    password = input("Enter Password: ")
    check = pwd_checker.search(password)
    
    while check:
        print(f"Your password: {password}")
        print("Thank you")
        break
    else:
        print("Try again")
        
        
        
'''  
# CODE 2: Simple password checker - must be 8+ chars and end with digit
pwd_checker = re.compile(r"([A-Za-z0-9$%#@]{7,}[0-9])")

while True:
    password = input("Enter Password: ")
    check = pwd_checker.fullmatch(password)
    
    while check:
        print(f"Your password: {password}")
        print("Thank you")
        break
    else:
        print("Try again")
        
'''