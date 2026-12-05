"""Unit tests for Rotting Oranges."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.graphs.rotting_oranges import oranges_rotting


class TestRottingOranges(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]],), 4)

    def test_case_2(self) -> None:
        self.assertEqual(oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]],), -1)

if __name__ == "__main__":
    unittest.main()
