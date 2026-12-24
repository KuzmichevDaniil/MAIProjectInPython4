import pytest

from algorithms.errors import IncorrectTypePassed
from algorithms.generators import generator_random
from algorithms.sorts import insertion, quick


@pytest.mark.parametrize("sort", [insertion, quick])
@pytest.mark.parametrize(
    "lst",
    [
        [0, 5, 4, 3, 2, 1],
        [1, 0, 2],
        [],
        [100],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        [4, 2, 665, 3, 454, 32],
        [0, 3, 4, 2, -100, 10, 34, 2, 1],
    ],
)
def test_sorts(sort, lst: list) -> None:
    """Проверяем правильность сортировки и сохранение исходного списка"""
    lst1 = lst.copy()
    lst2 = sort(lst)

    assert sorted(lst1) == lst2
    assert lst == lst1
    assert lst2 is not lst


@pytest.mark.parametrize("sort", [insertion, quick])
def test_sort_invalid_string(sort) -> None:
    """Проверяем обработку строки вместо списка"""

    with pytest.raises(IncorrectTypePassed):
        sort("Список")


@pytest.mark.parametrize("sort", [insertion, quick])
def test_sort_invalid_boolean(sort) -> None:
    """Проверяем обработку логического значения вместо списка"""

    with pytest.raises(IncorrectTypePassed):
        sort(True)


@pytest.mark.parametrize("sort", [insertion, quick])
def test_sort_random_list(sort) -> None:
    """Проверяем правильность сортировки случайных списков разных размеров"""

    for i in [100, 1000, 5000]:
        lst = generator_random(i)
        res = sorted(lst)

        assert res == sort(lst)
