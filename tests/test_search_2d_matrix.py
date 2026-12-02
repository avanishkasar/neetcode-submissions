"""Unit tests for Search a 2D Matrix."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.binary_search.search_2d_matrix import search_matrix


class TestSearch2dMatrix(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3), True)

    def test_case_2(self) -> None:
        self.assertEqual(search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13), False)

if __name__ == "__main__":
    unittest.main()
