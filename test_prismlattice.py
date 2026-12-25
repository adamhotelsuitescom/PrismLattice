# test_prismlattice.py
"""
Tests for PrismLattice module.
"""

import unittest
from prismlattice import PrismLattice

class TestPrismLattice(unittest.TestCase):
    """Test cases for PrismLattice class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PrismLattice()
        self.assertIsInstance(instance, PrismLattice)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PrismLattice()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
