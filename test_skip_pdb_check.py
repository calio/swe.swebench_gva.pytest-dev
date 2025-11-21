
import unittest

teardowns = []

class MyTestCase(unittest.TestCase):
    def setUp(self):
        pass
    
    @unittest.skip("hello")
    def test_one(self):
        pass
    
    def tearDown(self):
        teardowns.append(self.id())
        
def test_check_teardowns():
    assert teardowns == [], f"tearDown was called on skipped test: {teardowns}"
