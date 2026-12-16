def group_by_length(words: list[str]) -> dict[int, list[str]]:
    """Группирует список строк по их длине с сохранением исходного порядка."""
    result = {}

    for word in words:
        length = len(word)
        if length not in result:
            result[length] = []
        result[length].append(word)

    return result
