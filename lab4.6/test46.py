import unittest
from lab46 import compress_string


class TestCompressString(unittest.TestCase):
    def test_long_repeats(self) -> None:
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("aaaaaaaaaa"), "a10")
        self.assertEqual(compress_string("AAABBBCC"), "A3B3C2")

    def test_compressed_not_shorter_returns_original(self) -> None:
        # "aabb" -> "a2b2" (длина 4 == 4), должна вернуться исходная строка
        self.assertEqual(compress_string("aabb"), "aabb")
        # "aabbc" -> "a2b2c1" (длина 6 > 5), должна вернуться исходная строка
        self.assertEqual(compress_string("aabbc"), "aabbc")

    def test_no_repeating_characters(self) -> None:
        self.assertEqual(compress_string("abcdef"), "abcdef")
        self.assertEqual(compress_string("Python"), "Python")

    def test_single_character(self) -> None:
        # "a" -> "a1" (длина 2 > 1), должна вернуться исходная строка
        self.assertEqual(compress_string("a"), "a")
        self.assertEqual(compress_string("Z"), "Z")

    def test_empty_string(self) -> None:
        self.assertEqual(compress_string(""), "")


if __name__ == "__main__":
    unittest.main()
