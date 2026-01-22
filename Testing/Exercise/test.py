import unittest
import game

class Testgame(unittest.TestCase):
    def test_input(self):
        answer = 5
        guess = 5
        result = game.run_guess(guess, answer)
        self.assertTrue(result)
    
    def test_input_wrong_guess(self):
        answer = 5
        guess = 0
        result = game.run_guess(guess, answer)
        self.assertFalse(result)
    
    def test_input_wrong_number(self):
        answer = 5
        guess = 45
        result = game.run_guess(guess, answer)
        self.assertFalse(result)
        
    def test_input_wrong_string(self):
        answer = 5
        guess = 'sdkjfh'
        result = game.run_guess(guess, answer)
        self.assertRaises(ValueError)
    
if __name__ == '__main__':
    unittest.main()