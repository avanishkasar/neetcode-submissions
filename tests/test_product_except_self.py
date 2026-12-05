"""Unit tests for Product of Array Except Self."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.arrays.product_except_self import product_except_self


class TestProductExceptSelf(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(product_except_self([1, 2, 3, 4],), [24, 12, 8, 6])

    def test_case_2(self) -> None:
        self.assertEqual(product_except_self([-1, 1, 0, -3, 3],), [0, 0, 9, 0, 0])

if __name__ == "__main__":
    unittest.main()
