# I imported unittest package to help with testing (also makes reading/running unit tests easier)
import unittest
# Lets also import validate_username() function from main py file 
from usernameValidator import validate_username


class TestUsernameValidator(unittest.TestCase):

    # Test 1: Test a valid username
    def test_valid_username(self):
        self.assertEqual(validate_username("Student01"), [])

    # Test 2: Test a username containing invalid symbols 
    def test_invalid_symbols(self):
        errors = validate_username("stud#nt!")
        self.assertEqual(len(errors), 1)
        self.assertIn("invalid characters", errors[0])
        
    # Test 3: Test a username that exceeds the maximum length
    def test_exceeds_max_length(self):
        errors = validate_username("abcdefghijklm")  # 13 chars
        self.assertEqual(len(errors), 1)
        self.assertIn("too long", errors[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)