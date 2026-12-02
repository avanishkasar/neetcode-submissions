"""Unit tests for Validate Binary Search Tree."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.trees.validate_bst import is_valid_bst_list


class TestValidateBst(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(is_valid_bst_list([2, 1, 3],), True)

    def test_case_2(self) -> None:
        self.assertEqual(is_valid_bst_list([5, 1, 4, None, None, 3, 6],), False)

if __name__ == "__main__":
    unittest.main()
