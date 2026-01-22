# Error handling example with detailed comments

while True:  # Infinite loop to repeatedly prompt the user until valid input is provided
    try:
        # Prompt the user to enter their age and convert it to an integer
        age = int(input("Enter your age: "))
        print(age)  # Print the entered age
        10 / age  # Attempt to divide 10 by the entered age

    # Handle the case where the input is not a valid integer
    except ValueError:
        print("Please enter a valid number")

    # will never be executed because it is already raised
    except ValueError:
        print("!!!!!")

    # Handle the case where the user enters 0 (division by zero)
    except ZeroDivisionError:
        print("Enter an age greater than 0")

    # Handle any other unexpected exceptions
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    else:  # If no exceptions occur, execute this block
        print("Thank you")  # Thank the user for valid input
        break  # Exit the loop
