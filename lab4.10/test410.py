import pytest
from lab410 import divide_elements


def test_positive_numbers() -> None:
    assert divide_elements([10, 20, 30], 5) == [2.0, 4.0, 6.0]


def test_negative_numbers() -> None:
    assert divide_elements([-10, 20, -30], -2) == [5.0, -10.0, 15.0]
    assert divide_elements([-10, -20], 4) == [-2.5, -5.0]


def test_floating_point_numbers() -> None:
    result = divide_elements([0.3, 1.5, 2.4], 0.3)
    assert result == pytest.approx([1.0, 5.0, 8.0])


def test_empty_list() -> None:
    assert divide_elements([], 5) == []


@pytest.mark.parametrize("zero_divisor", [0, 0.0, -0.0])
def test_division_by_zero_raises_value_error(zero_divisor: int | float) -> None:
    with pytest.raises(ValueError, match="Делитель не может быть равен нулю"):
        divide_elements([1, 2, 3], zero_divisor)


def test_division_by_zero_on_empty_list_raises() -> None:
    with pytest.raises(ValueError):
        divide_elements([], 0)
