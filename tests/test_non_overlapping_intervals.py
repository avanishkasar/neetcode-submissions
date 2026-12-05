"""Unit tests for Non-overlapping Intervals."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.intervals.non_overlapping_intervals import erase_overlap_intervals


class TestNonOverlappingIntervals(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]],), 1)

    def test_case_2(self) -> None:
        self.assertEqual(erase_overlap_intervals([[1, 2], [1, 2], [1, 2]],), 2)

if __name__ == "__main__":
    unittest.main()
