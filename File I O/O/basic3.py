try:
    with open("sad.text", mode="r") as my_file:
        print(my_file.read())

except FileNotFoundError as err:
    print("File does not exist")
    raise err
except IOError as err:
    print("IOError", err)
