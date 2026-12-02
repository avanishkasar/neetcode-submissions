"""Unit tests for Insert Interval."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.intervals.insert_interval import insert_interval


class TestInsertInterval(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(insert_interval([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]])

    def test_case_2(self) -> None:
        self.assertEqual(insert_interval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]), [[1, 2], [3, 10], [12, 16]])

if __name__ == "__main__":
    unittest.main()
