"""Unit tests for Last Stone Weight."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.heap.last_stone_weight import last_stone_weight


class TestLastStoneWeight(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(last_stone_weight([2, 7, 4, 1, 8, 1],), 1)

    def test_case_2(self) -> None:
        self.assertEqual(last_stone_weight([1],), 1)

if __name__ == "__main__":
    unittest.main()
