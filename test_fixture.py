"""Synthetic test that gives the reusable workflow something to run."""
import unittest


class FixtureTest(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(1 + 1, 2)


if __name__ == "__main__":
    unittest.main()
