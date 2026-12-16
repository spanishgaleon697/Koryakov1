def compress_string(text: str) -> str:
    """Выполняет базовое сжатие строки с подсчетом подряд идущих символов.
    Если сжатая строка не короче исходной, возвращает исходную строку.
    """
    if not text:
        return text

    parts: list[str] = []
    current_char = text[0]
    count = 1

    for char in text[1:]:
        if char == current_char:
            count += 1
        else:
            parts.append(f"{current_char}{count}")
            current_char = char
            count = 1

    parts.append(f"{current_char}{count}")
    compressed = "".join(parts)

    return compressed if len(compressed) < len(text) else text
