"""Unit tests for Pow(x, n)."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.math_geometry.pow_xn import my_pow


class TestPowXn(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(my_pow(2.0, 10), 1024.0)

    def test_case_2(self) -> None:
        self.assertEqual(my_pow(2.1, 3), 9.261)

if __name__ == "__main__":
    unittest.main()
