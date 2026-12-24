import pytest

from algorithms.errors import IncorrectTypePassed, NegativeNumber
from algorithms.stair import stair_iter, stair_recur


@pytest.mark.parametrize("stair", [stair_recur, stair_iter])
def test_stairs(stair) -> None:
    """Проверяем правильность подсчёта способов подъёма по лестнице"""

    assert stair(0) == 1
    assert stair(3) == 3
    assert stair(7) == 21
    assert stair(12) == 233
    assert stair(24) == 75025
    assert stair(27) == 317811
    assert stair(30) == 1346269


@pytest.mark.parametrize("stair", [stair_recur, stair_iter])
def test_stairs_invalid(stair) -> None:
    """Проверяем обработку недопустимых значений количества ступенек"""

    with pytest.raises(NegativeNumber):
        stair(-100)

    with pytest.raises(IncorrectTypePassed):
        stair("число")

    with pytest.raises(IncorrectTypePassed):
        stair(False)

    with pytest.raises(IncorrectTypePassed):
        stair(1.0)

    with pytest.raises(IncorrectTypePassed):
        stair(None)
