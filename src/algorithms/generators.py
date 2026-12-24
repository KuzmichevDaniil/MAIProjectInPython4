import random

from .errors import IncorrectTypePassed, NegativeNumber
from .sorts import quick


def valid_generator(size: int) -> None:
    """Проверяем, что размер списка задан целым неотрицательным числом"""
    if not isinstance(size, int) or isinstance(size, bool):
        raise IncorrectTypePassed(size)

    if size < 0:
        raise NegativeNumber


def generator_random(size: int, seed: int = 1) -> list[int]:
    """Возвращаем список случайных целых чисел от −100 до 100"""

    valid_generator(size)

    random.seed(seed)
    return [random.randint(-100, 100) for _ in range(size)]


def generator_sort(size: int, seed: int = 1) -> list[int]:
    """Возвращаем случайные числа в порядке возрастания"""

    return quick(generator_random(size, seed))


def generator_reverse(size: int, seed: int = 1) -> list[int]:
    """Возвращаем случайные числа в порядке убывания"""

    lst = generator_random(size, seed)
    return quick(lst)[::-1]


def generator_nearly_sort(size: int, seed: int = 1) -> list[int]:
    """Меняем местами соседей в начале каждой тройки отсортированного списка"""

    lst = quick(generator_random(size, seed))

    for i in range(0, len(lst) - 1, 3):
        lst[i], lst[i + 1] = lst[i + 1], lst[i]

    return lst


def generator_more_duplicate(size: int, seed: int = 1) -> list[int]:
    """Возвращаем список с частыми повторами чисел от −5 до 5"""

    valid_generator(size)

    random.seed(seed)
    return [random.randint(-5, 5) for _ in range(size)]
