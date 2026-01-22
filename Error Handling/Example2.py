# Error Handling


# def sum(num1, num2):
#     try:
#         return num1 + num2
#     except TypeError as err:
#         print(f"Please Enter the number: {err}")
#         print(err)


# print(sum(1, '2'))


def sum(num1, num2):
    try:
        return num1 / num2
    except (TypeError, ZeroDivisionError) as err:
        print("Opps")
        print(err)


# print(sum(1, '2'))
print(sum(1, 0))
