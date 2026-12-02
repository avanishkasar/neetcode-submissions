"""Unit tests for Rotate Image."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.math_geometry.rotate_image import rotate_image


class TestRotateImage(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(rotate_image([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [[7, 4, 1], [8, 5, 2], [9, 6, 3]])

    def test_case_2(self) -> None:
        self.assertEqual(rotate_image([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],), [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]])

if __name__ == "__main__":
    unittest.main()
