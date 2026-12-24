import pytest

from algorithms.generators import (
    generator_more_duplicate,
    generator_nearly_sort,
    generator_random,
    generator_reverse,
    generator_sort,
)


@pytest.mark.parametrize(
    "generator",
    [
        generator_random,
        generator_more_duplicate,
        generator_nearly_sort,
        generator_reverse,
        generator_sort,
    ],
)
def test_generator(generator) -> None:
    """Проверяем размер списка и генерацию с заданным seed"""

    lst = generator(50, seed=20)

    assert len(lst) == 50
    assert lst == generator(50, seed=20)
    assert lst != generator(50, seed=10)
    assert generator(0) == []
