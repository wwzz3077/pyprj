import unittest
import sys
import os
from unittest.mock import patch
from io import StringIO

# Add the parent directory to the path so we can import p2 modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from p2.cli.cli1 import main


class TestCli1(unittest.TestCase):
    """Test cases for the CLI1 module"""
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_output(self, mock_stdout):
        """Test that main() produces expected output"""
        main()
        output = mock_stdout.getvalue().strip()
        self.assertEqual(output, "Hello from p2.utils.hello!")
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_main_prints_something(self, mock_stdout):
        """Test that main() prints something to stdout"""
        main()
        output = mock_stdout.getvalue()
        self.assertNotEqual(output, "")
        self.assertTrue(len(output.strip()) > 0)


if __name__ == '__main__':
    unittest.main()