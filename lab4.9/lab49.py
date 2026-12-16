PUNCTUATION = '.,!?;:"\'()[]{}<>-—–…«»„“/\\|@#$%^&*_~`+='


def word_frequency(text: str) -> dict[str, int]:
    """Подсчитывает частоту слов в тексте в нижнем регистре,
    очищая слова от знаков препинания по краям.
    """
    counts = {}

    for raw_word in text.split():
        cleaned = raw_word.strip(PUNCTUATION).lower()
        if not cleaned:
            continue

        if cleaned not in counts:
            counts[cleaned] = 0
        counts[cleaned] += 1

    return counts
