import unittest
import sys
import os

# Add the parent directory to the path so we can import p2 modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestProjectStructure(unittest.TestCase):
    """Test cases for project structure and imports"""
    
    def test_can_import_p2_package(self):
        """Test that we can import the p2 package"""
        try:
            import p2
            self.assertTrue(True)
        except ImportError:
            self.fail("Cannot import p2 package")
    
    def test_can_import_utils_hello(self):
        """Test that we can import hello from utils"""
        try:
            from p2.utils.hello import hello
            self.assertTrue(callable(hello))
        except ImportError:
            self.fail("Cannot import hello from p2.utils.hello")
    
    def test_can_import_cli1(self):
        """Test that we can import cli1 module"""
        try:
            from p2.cli.cli1 import main
            self.assertTrue(callable(main))
        except ImportError:
            self.fail("Cannot import main from p2.cli.cli1")


if __name__ == '__main__':
    unittest.main()