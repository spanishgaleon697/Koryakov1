SPECIAL_CHARS = set('!@#$%^&*()_+-=[]{}|;:\'",.<>?/\\~`')


def is_strong_password(password: str) -> bool:
    """Проверяет надежность пароля:
    - длина не менее 8 символов;
    - минимум 1 заглавная буква;
    - минимум 1 строчная буква;
    - минимум 1 цифра;
    - минимум 1 спецсимвол.
    """
    if len(password) < 8:
        return False

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in SPECIAL_CHARS for char in password)

    return has_upper and has_lower and has_digit and has_special
