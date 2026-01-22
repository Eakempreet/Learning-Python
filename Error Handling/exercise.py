while True:
    try:

        age = int(input("Enter your age: "))
        print(age)
        10 / age

    except ValueError:
        print("Please enter a valid number")
        continue

    except ZeroDivisionError:
        print("Enter an age greater than 0")
        break

    else:
        print("Thank you")

    finally:   # always executes no matter of break or continue
        print("Okay! I'm finally done")
    print("Can you hear me")
