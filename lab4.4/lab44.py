def is_pangram(text: str) -> bool:
    """Проверяет, содержит ли строка все 33 буквы русского алфавита."""
    alphabet = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
    return alphabet <= set(text.lower())
