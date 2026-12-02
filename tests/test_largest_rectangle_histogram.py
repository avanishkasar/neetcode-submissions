"""Unit tests for Largest Rectangle in Histogram."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.stacks.largest_rectangle_histogram import largest_rectangle_area


class TestLargestRectangleHistogram(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(largest_rectangle_area([2, 1, 5, 6, 2, 3],), 10)

    def test_case_2(self) -> None:
        self.assertEqual(largest_rectangle_area([2, 4],), 4)

if __name__ == "__main__":
    unittest.main()
