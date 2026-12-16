def divide_elements(numbers: list[int | float], divisor: int | float) -> list[float]:
    """Делит каждый элемент списка на заданный делитель и возвращает новый список.
    Выбрасывает ValueError, если делитель равен 0.
    """
    if divisor == 0:
        raise ValueError("Делитель не может быть равен нулю.")

    return [num / divisor for num in numbers]
