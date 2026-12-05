"""Unit tests for Longest Increasing Subsequence."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.dp.longest_increasing_subseq import length_of_lis


class TestLongestIncreasingSubseq(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18],), 4)

    def test_case_2(self) -> None:
        self.assertEqual(length_of_lis([0, 1, 0, 3, 2, 3],), 4)

if __name__ == "__main__":
    unittest.main()
