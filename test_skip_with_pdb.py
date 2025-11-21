import unittest

class MyTestCase(unittest.TestCase):
    def setUp(self):
        pass
    
    @unittest.skip("hello")
    def test_one(self):
        pass
    
    def test_two(self):
        pass
    
    def tearDown(self):
        # This should not raise an error for skipped tests
        pass
