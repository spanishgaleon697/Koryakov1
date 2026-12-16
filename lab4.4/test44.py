import pytest
from lab44 import is_pangram


@pytest.mark.parametrize(
    "text",
    [
        "Съешь же ещё этих мягких французских булок, да выпей чаю.",
        "СЪЕШЬ ЖЕ ЕЩЁ ЭТИХ МЯГКИХ ФРАНЦУЗСКИХ БУЛОК, ДА ВЫПЕЙ ЧАЮ.",
        "Широкая электрификация южных губерний даст мощный толчок подъёму сельского хозяйства.",
    ],
)
def test_valid_pangrams(text: str) -> None:
    assert is_pangram(text) is True


@pytest.mark.parametrize(
    "text",
    [
        # Нет буквы 'ё' ("еще" вместо "ещё")
        "Съешь же еще этих мягких французских булок, да выпей чаю.",
        # Нет букв 'ъ' и 'ь'
        "Съеш же ещё этих мягких французских булок, да выпей чаю.",
        "Привет, мир!",
    ],
)
def test_missing_letters(text: str) -> None:
    assert is_pangram(text) is False


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "1234567890!@#$%^&*()_+-=",
    ],
)
def test_empty_and_special_chars(text: str) -> None:
    assert is_pangram(text) is False


def test_pangram_with_numbers_and_symbols() -> None:
    text = "123! Съешь [же] ЕЩЁ (42) этих — мягких @французских# булок, да выпей чаю?!"
    assert is_pangram(text) is True
