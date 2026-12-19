# test_cryptonftstudiopro.py
"""
Tests for CryptoNFTStudioPro module.
"""

import unittest
from cryptonftstudiopro import CryptoNFTStudioPro

class TestCryptoNFTStudioPro(unittest.TestCase):
    """Test cases for CryptoNFTStudioPro class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTStudioPro()
        self.assertIsInstance(instance, CryptoNFTStudioPro)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTStudioPro()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
