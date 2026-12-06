import unittest

from legacy import normalize_customer
from orders import summarize


class ExistingTests(unittest.TestCase):
    def test_legacy_key(self):
        self.assertEqual(normalize_customer(" alice "), "ALICE")

    def test_adds_cents(self):
        self.assertEqual(summarize(["a,Alice,120", "b,alice,80"]), {"ALICE": 200})

    def test_returns_credit(self):
        self.assertEqual(summarize(["a,Alice,-30"]), {"ALICE": -30})


if __name__ == "__main__":
    unittest.main()
