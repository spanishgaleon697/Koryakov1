def flatten_list(nested_list: list) -> list:
    """Преобразует список произвольной глубины вложенности в одномерный список
    с сохранением исходного порядка элементов.
    """
    result = []

    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)

    return result
