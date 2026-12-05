"""Unit tests for Encode and Decode Strings."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.strings.encode_decode_strings import roundtrip


class TestEncodeDecodeStrings(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(roundtrip(['lint', 'code', 'love', 'you'],), ['lint', 'code', 'love', 'you'])

    def test_case_2(self) -> None:
        self.assertEqual(roundtrip(['we', 'say', ':', 'yes', '!@#$%'],), ['we', 'say', ':', 'yes', '!@#$%'])

if __name__ == "__main__":
    unittest.main()
