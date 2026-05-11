# test_statforge.py
"""
Tests for StatForge module.
"""

import unittest
from statforge import StatForge

class TestStatForge(unittest.TestCase):
    """Test cases for StatForge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = StatForge()
        self.assertIsInstance(instance, StatForge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = StatForge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
