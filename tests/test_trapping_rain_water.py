"""Unit tests for Trapping Rain Water."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.two_pointers.trapping_rain_water import trap


class TestTrappingRainWater(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],), 6)

    def test_case_2(self) -> None:
        self.assertEqual(trap([4, 2, 0, 3, 2, 5],), 9)

if __name__ == "__main__":
    unittest.main()
