# Recursion
# when Function calls itself


# Factorial

def fact(num):
    if num == 1 or num == 0:
        return 1
    else:
        return num * fact(num-1)


def fibbo(digits):
    if digits == 0:
        return 0
    elif digits == 1:
        return 1
    else:
        return fibbo(digits-1) + fibbo(digits-2)


n = int(input('Enter the Number: '))
f = fact(n)

print(f'Factorial of {n}: {f}')


num = int(input('Enter the digit for fibbo: '))
result = fibbo(num)

print(f'The {num} digit of fibbonaci sequence: {result}')
