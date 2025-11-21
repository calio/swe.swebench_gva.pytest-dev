import unittest
import sys

# Track teardown calls
teardowns = []

class MyTestCase(unittest.TestCase):
    def setUp(self):
        pass
    
    @unittest.skip("hello")
    def test_one(self):
        pass
    
    def tearDown(self):
        teardowns.append(self.id())

if __name__ == '__main__':
    # Run with unittest
    suite = unittest.TestLoader().loadTestsFromTestCase(MyTestCase)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print(f"\nTeardowns called: {teardowns}")
    print(f"Expected: [] (empty, since test was skipped)")
    
    if teardowns:
        print("FAIL: tearDown was called on skipped test!")
        sys.exit(1)
    else:
        print("PASS: tearDown was not called on skipped test")
        sys.exit(0)
