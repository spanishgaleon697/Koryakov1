def count_vowels(text: str) -> int:
    """Подсчитывает количество гласных букв (русских и английских) в строке."""
    vowels = set("aeiouyаеёиоуыэюя")
    result = 0
    for char in text.lower():
        if char in vowels:
            result += 1
    return result
