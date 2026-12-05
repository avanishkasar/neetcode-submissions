"""Unit tests for Longest Common Subsequence."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.dp.longest_common_subseq import longest_common_subsequence


class TestLongestCommonSubseq(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(longest_common_subsequence('abcde', 'ace'), 3)

    def test_case_2(self) -> None:
        self.assertEqual(longest_common_subsequence('abc', 'abc'), 3)

if __name__ == "__main__":
    unittest.main()
