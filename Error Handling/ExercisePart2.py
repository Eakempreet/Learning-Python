while True:
    try:

        age = int(input("Enter your age: "))
        print(age)
        10 / age
        raise Exception('Hey cut it out')  # to raise our own errors
    except ZeroDivisionError:
        print("Enter an age greater than 0")
        break
    else:
        print("Thank you")
    finally:
        print("Okay! I'm finally done")
    print("Can you hear me")
