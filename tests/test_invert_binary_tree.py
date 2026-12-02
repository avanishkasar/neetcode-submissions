"""Unit tests for Invert Binary Tree."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.trees.invert_binary_tree import invert_from_list


class TestInvertBinaryTree(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(invert_from_list([4, 2, 7, 1, 3, 6, 9],), [4, 7, 2, 9, 6, 3, 1])

    def test_case_2(self) -> None:
        self.assertEqual(invert_from_list([2, 1, 3],), [2, 3, 1])

if __name__ == "__main__":
    unittest.main()
