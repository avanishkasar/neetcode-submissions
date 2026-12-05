"""Unit tests for Spiral Matrix."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.math_geometry.spiral_matrix import spiral_order


class TestSpiralMatrix(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [1, 2, 3, 6, 9, 8, 7, 4, 5])

    def test_case_2(self) -> None:
        self.assertEqual(spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])

if __name__ == "__main__":
    unittest.main()
