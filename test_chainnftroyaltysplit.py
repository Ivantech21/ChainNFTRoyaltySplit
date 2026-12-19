# test_chainnftroyaltysplit.py
"""
Tests for ChainNFTRoyaltySplit module.
"""

import unittest
from chainnftroyaltysplit import ChainNFTRoyaltySplit

class TestChainNFTRoyaltySplit(unittest.TestCase):
    """Test cases for ChainNFTRoyaltySplit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainNFTRoyaltySplit()
        self.assertIsInstance(instance, ChainNFTRoyaltySplit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainNFTRoyaltySplit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
