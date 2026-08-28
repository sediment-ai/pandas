"""Verifier for the disposable Sediment compatibility spike."""

import unittest

from addition import add


class AdditionTest(unittest.TestCase):
    def test_adds_positive_integers(self) -> None:
        self.assertEqual(add(7, 5), 12)


if __name__ == "__main__":
    unittest.main()
