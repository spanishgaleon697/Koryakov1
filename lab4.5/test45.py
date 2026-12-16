from lab45 import group_by_length


def test_different_lengths_and_order() -> None:
    words = ["кот", "собака", "дом", "слон", "тигр", "я"]
    expected = {
        3: ["кот", "дом"],
        6: ["собака"],
        4: ["слон", "тигр"],
        1: ["я"],
    }
    assert group_by_length(words) == expected


def test_same_length_words() -> None:
    words = ["мир", "лес", "сон", "код"]
    expected = {
        3: ["мир", "лес", "сон", "код"],
    }
    assert group_by_length(words) == expected


def test_empty_list() -> None:
    assert group_by_length([]) == {}


def test_list_with_empty_strings() -> None:
    words = ["", "а", "", "бв", ""]
    expected = {
        0: ["", "", ""],
        1: ["а"],
        2: ["бв"],
    }
    assert group_by_length(words) == expected


def test_duplicate_words_preserved() -> None:
    words = ["python", "go", "python", "rust", "go"]
    expected = {
        6: ["python", "python"],
        2: ["go", "go"],
        4: ["rust"],
    }
    assert group_by_length(words) == expected
