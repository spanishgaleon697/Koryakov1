def find_common_elements(list1: list, list2: list) -> list:
    """Возвращает список общих элементов двух списков без дубликатов
    с сохранением порядка их первого появления в первом списке.
    """
    set2 = set(list2)
    seen = set()
    result = []
    for item in list1:
        if item in set2 and item not in seen:
            seen.add(item)
            result.append(item)

    return result
