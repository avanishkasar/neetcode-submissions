"""Unit tests for Two Sum II — Input Array Is Sorted."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.two_pointers.two_sum_sorted import two_sum_sorted


class TestTwoSumSorted(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(two_sum_sorted([2, 7, 11, 15], 9), [1, 2])

    def test_case_2(self) -> None:
        self.assertEqual(two_sum_sorted([2, 3, 4], 6), [1, 3])

if __name__ == "__main__":
    unittest.main()
