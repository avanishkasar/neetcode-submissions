"""Unit tests for Contains Duplicate."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.arrays.contains_duplicate import contains_duplicate


class TestContainsDuplicate(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(contains_duplicate([1, 2, 3, 1],), True)

    def test_case_2(self) -> None:
        self.assertEqual(contains_duplicate([1, 2, 3, 4],), False)

if __name__ == "__main__":
    unittest.main()
