import unittest
from lab41 import count_vowels

class TestCountVowels(unittest.TestCase):
    def test_empty_string(self) -> None:
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self) -> None:
        self.assertEqual(count_vowels("bcdfghjklmnpqrstvwxz"), 0)
        self.assertEqual(count_vowels("бвгджзклмнпрстфхцчшщъь"), 0)
        self.assertEqual(count_vowels("12345!@#$%"), 0)

    def test_mixed_case(self) -> None:
        self.assertEqual(count_vowels("HeLlO WoRlD"), 3)
        self.assertEqual(count_vowels("ПрИвЕт, МиР!"), 3)
        self.assertEqual(count_vowels("ЁжИк И КрОт"), 4)

    def test_digits_and_punctuation(self) -> None:
        text = "Python 3.14 — это круто! (100%)"
        # Гласные: y, o, э, о, у, о -> 6
        self.assertEqual(count_vowels(text), 6)

    def test_only_vowels(self) -> None:
        self.assertEqual(count_vowels("AEIOUYaeiouy"), 12)
        self.assertEqual(count_vowels("АЕЁИОУЫЭЮЯаеёиоуыэюя"), 20)

if __name__ == "__main__":
    unittest.main()
