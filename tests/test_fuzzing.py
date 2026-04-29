import unittest
from near_fuzzing import deterministic_cases

class FuzzingTests(unittest.TestCase):
    def test_deterministic_cases_are_present(self):
        cases = list(deterministic_cases())
        self.assertGreaterEqual(len(cases), 4)
        self.assertIn("account_id", cases[0])

if __name__ == "__main__":
    unittest.main()
