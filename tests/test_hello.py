import unittest
import sys
import os

# Add the parent directory to the path so we can import p2 modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from p2.utils.hello import hello


class TestHelloFunction(unittest.TestCase):
    """Test cases for the hello function from p2.utils.hello"""
    
    def test_hello_returns_string(self):
        """Test that hello() returns a string"""
        result = hello()
        self.assertIsInstance(result, str)
    
    def test_hello_contains_expected_text(self):
        """Test that hello() returns expected message"""
        result = hello()
        self.assertEqual(result, "Hello from p2.utils.hello!")
    
    def test_hello_not_empty(self):
        """Test that hello() doesn't return empty string"""
        result = hello()
        self.assertNotEqual(result, "")
        self.assertTrue(len(result) > 0)


if __name__ == '__main__':
    unittest.main()