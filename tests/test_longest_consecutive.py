"""Unit tests for Longest Consecutive Sequence."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.arrays.longest_consecutive import longest_consecutive


class TestLongestConsecutive(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(longest_consecutive([100, 4, 200, 1, 3, 2],), 4)

    def test_case_2(self) -> None:
        self.assertEqual(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1],), 9)

if __name__ == "__main__":
    unittest.main()
