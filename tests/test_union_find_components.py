"""Unit tests for Number of Connected Components (Union-Find)."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.graphs.union_find_components import count_components


class TestUnionFindComponents(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(count_components(5, [[0, 1], [1, 2], [3, 4]]), 2)

    def test_case_2(self) -> None:
        self.assertEqual(count_components(5, [[0, 1], [1, 2], [2, 3], [3, 4]]), 1)

if __name__ == "__main__":
    unittest.main()
