"""Unit tests for Binary Search."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.binary_search.binary_search import binary_search


class TestBinarySearch(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(binary_search([-1, 0, 3, 5, 9, 12], 9), 4)

    def test_case_2(self) -> None:
        self.assertEqual(binary_search([-1, 0, 3, 5, 9, 12], 2), -1)

if __name__ == "__main__":
    unittest.main()
