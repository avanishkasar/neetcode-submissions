"""Unit tests for Course Schedule."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.graphs.course_schedule import can_finish


class TestCourseSchedule(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(can_finish(2, [[1, 0]]), True)

    def test_case_2(self) -> None:
        self.assertEqual(can_finish(2, [[1, 0], [0, 1]]), False)

if __name__ == "__main__":
    unittest.main()
