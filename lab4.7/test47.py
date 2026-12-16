import pytest
from lab47 import is_strong_password


@pytest.mark.parametrize(
    "password",
    [
        "Str0ng!Pass",      # 11 символов, все условия соблюдены
        "Ab1!defg",         # Ровно 8 символов (граничное значение)
        "P@ssw0rd_2026#",   # Несколько спецсимволов и цифр
        "Пароль123!",       # Работает и с кириллицей
    ],
)
def test_valid_passwords(password: str) -> None:
    assert is_strong_password(password) is True


@pytest.mark.parametrize(
    "password",
    [
        "",
        "Ab1!",             # 4 символа
        "Ab1!def",          # 7 символов (на 1 меньше минимума)
    ],
)
def test_too_short_password(password: str) -> None:
    assert is_strong_password(password) is False


def test_missing_uppercase() -> None:
    assert is_strong_password("weakpass1!") is False


def test_missing_lowercase() -> None:
    assert is_strong_password("WEAKPASS1!") is False


def test_missing_digit() -> None:
    assert is_strong_password("WeakPass!") is False


def test_missing_special_character() -> None:
    assert is_strong_password("WeakPass123") is False
