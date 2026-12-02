"""Unit tests for Same Tree."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.trees.same_tree import is_same_tree_list


class TestSameTree(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(is_same_tree_list([1, 2, 3], [1, 2, 3]), True)

    def test_case_2(self) -> None:
        self.assertEqual(is_same_tree_list([1, 2], [1, None, 2]), False)

if __name__ == "__main__":
    unittest.main()
