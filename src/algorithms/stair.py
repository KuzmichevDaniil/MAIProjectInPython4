from .errors import IncorrectTypePassed, NegativeNumber


def stair_iter(n: int) -> int:
    """Вычисляем в цикле число способов подняться на n ступенек"""
    if not isinstance(n, int) or isinstance(n, bool):
        raise IncorrectTypePassed(n)
    if n < 0:
        raise NegativeNumber

    prev, curr = 1, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr

    return curr


def stair_recur(n: int) -> int:
    """Рекурсивно считаем способы подъёма на n ступенек"""
    if not (isinstance(n, int)) or isinstance(n, bool):
        raise IncorrectTypePassed(n)
    if n < 0:
        raise NegativeNumber

    res = {0: 1, 1: 1}

    def cnt(key: int) -> int:
        """Возвращает число способов добраться до ступеньки key"""
        if key not in res:
            res[key] = cnt(key - 1) + cnt(key - 2)

        return res[key]

    return cnt(n)
