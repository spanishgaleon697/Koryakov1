import pytest
from lab49 import word_frequency


@pytest.fixture
def sample_text_mixed_case() -> str:
    return "Cat and cat! The CAT saw another cat."


@pytest.fixture
def sample_text_with_punctuation() -> str:
    return '«Привет, мир!» — сказал кот. Мир, привет... (Кот? Да, кот!)'


def test_case_insensitivity(sample_text_mixed_case: str) -> None:
    result = word_frequency(sample_text_mixed_case)
    assert result == {
        "cat": 4,
        "and": 1,
        "the": 1,
        "saw": 1,
        "another": 1,
    }


def test_punctuation_stripping(sample_text_with_punctuation: str) -> None:
    result = word_frequency(sample_text_with_punctuation)
    assert result == {
        "привет": 2,
        "мир": 2,
        "сказал": 1,
        "кот": 3,
        "да": 1,
    }


def test_hyphenated_and_apostrophe_words_preserved() -> None:
    text = "It's a well-known fact, well-known!"
    result = word_frequency(text)
    assert result == {
        "it's": 1,
        "a": 1,
        "well-known": 2,
        "fact": 1,
    }


@pytest.mark.parametrize("empty_input", ["", "   \t\n  ", "!!! ... --- ???"])
def test_empty_and_only_punctuation(empty_input: str) -> None:
    assert word_frequency(empty_input) == {}
