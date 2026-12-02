"""Unit tests for Minimum Window Substring."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.sliding_window.min_window_substring import min_window


class TestMinWindowSubstring(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(min_window('ADOBECODEBANC', 'ABC'), 'BANC')

    def test_case_2(self) -> None:
        self.assertEqual(min_window('a', 'a'), 'a')

if __name__ == "__main__":
    unittest.main()
