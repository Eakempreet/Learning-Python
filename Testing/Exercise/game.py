import random

def run_guess(guess, number):
    try:
        guess = int(guess)
        if 0 < guess < 11:
            if guess == number:
                print("Correct Answer")
                print("Game Over")
                return True
            else:
                print("Try Again")
                return False
    except ValueError:
        return ValueError            
if __name__ == '__main__':
    
    number = random.randint(1,10)
    
    while True:
        try:
            guess = int(input('Enter the number: '))
            if run_guess(guess, number):
                break
        except ValueError:
            print('Please enter a number')
            continue
    
