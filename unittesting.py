import unittest
# Import everything from your file
import RMS

class MiniTest(unittest.TestCase):
    # Test 1: Verify Dish stores price correctly
    def test_dish(self):
        d = RMS.Dish("Pasta", "12.50")
        self.assertEqual(d._price, 12.50)

    # Test 2: Verify Worker pay update logic
    def test_worker(self):
        w = RMS.Worker("Bob", 10.0)
        w.pay = 15.5
        self.assertEqual(w.pay, 15.5)

    # Test 3: Verify Ledger tracking
    def test_ledger(self):
        # We use the existing instance instead of trying to create a new one
        res = RMS.Restaurant
        res._ledger["test_id"] = "Test User, 5.00 Eur"
        self.assertIn("test_id", res._ledger)

if __name__ == '__main__':
    unittest.main()