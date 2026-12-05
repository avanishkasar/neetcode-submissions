"""Unit tests for Edit Distance."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.dp.edit_distance import min_distance


class TestEditDistance(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(min_distance('horse', 'ros'), 3)

    def test_case_2(self) -> None:
        self.assertEqual(min_distance('intention', 'execution'), 5)

if __name__ == "__main__":
    unittest.main()
