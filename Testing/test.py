# '''
# What is Testing in Python?
# Simple Definition:
# Testing is writing code to check if your other code
# works correctly. It's like having a robot that
# automatically verifies your functions do what 
# they're supposed to do.

# Why Test?
# Real Life Analogy:
# Like a chef tasting food before serving (manual testing)
# Or having a quality control robot taste every dish 
# automatically (automated testing)

# Benefits:
# ✅ Catch bugs early
# ✅ Confidence when changing code
# ✅ Documents how code should work
# ✅ Saves time in long run
# Types of Tests
# Unit Tests - Test individual functions (most common)
# Integration Tests - Test how parts work together
# End-to-End Tests - Test entire workflows
# '''

# always use for development not for users
# eg. pylint or pyflakes
# eg. Autopep8



import unittest
import main # our main module

class TestMain(unittest.TestCase):
    def setUp(self):
        print('About to test a function')
    
    def test_do_stuff(self):
        '''
        Helloooo
        '''
        test_param = 10
        result = main.do_stuff(test_param)
        self.assertEqual(result, 15)
        
    def test_do_stuff2(self):
        test_param = 'asjkhdkj'
        result = main.do_stuff(test_param)
        # self.assertTrue(isinstance(result, ValueError))
        # OR
        self.assertIsInstance(result, ValueError)

    def test_do_stuff3(self):
        test_param = None
        result = main.do_stuff(test_param)
        self.assertEqual(result, "Please Enter Number")

    def test_do_stuff4(self):
        test_param = ''
        result = main.do_stuff(test_param)
        self.assertEqual(result, "Please Enter Number")
        
    def test_do_stuff5(self):
        test_param = 0
        result = main.do_stuff(test_param)
        self.assertEqual(result, 5)
        
    def tearDown(self):
        print("Closing File or dumping temp data")

if __name__ == '__main__':
    unittest.main()


