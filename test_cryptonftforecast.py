# test_cryptonftforecast.py
"""
Tests for CryptoNFTForecast module.
"""

import unittest
from cryptonftforecast import CryptoNFTForecast

class TestCryptoNFTForecast(unittest.TestCase):
    """Test cases for CryptoNFTForecast class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTForecast()
        self.assertIsInstance(instance, CryptoNFTForecast)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTForecast()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
