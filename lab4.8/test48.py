import pytest
from lab48 import flatten_list


def test_already_flat_list() -> None:
    assert flatten_list([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_deeply_nested_list() -> None:
    nested = [1, [2, [3, 4], 5], 6]
    assert flatten_list(nested) == [1, 2, 3, 4, 5, 6]

    very_deep = [[[[[1]]]], [2, [3, [4, [5]]]]]
    assert flatten_list(very_deep) == [1, 2, 3, 4, 5]


@pytest.mark.parametrize(
    "nested, expected",
    [
        ([[], [1, []], [[], 2], []], [1, 2]),
        ([[], [[]], [[[]]]], []),
    ],
)
def test_empty_sublists(nested: list, expected: list) -> None:
    assert flatten_list(nested) == expected


def test_empty_root_list() -> None:
    assert flatten_list([]) == []


def test_mixed_types_preserved() -> None:
    # Строки и кортежи не должны разворачиваться как списки
    nested = ["abc", [1, (2, 3)], [None, True]]
    assert flatten_list(nested) == ["abc", 1, (2, 3), None, True]
