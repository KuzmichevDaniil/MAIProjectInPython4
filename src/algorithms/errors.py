from typing import Any


class AlgorithmsErrors(Exception):
    """Базовый класс исключений библиотеки"""


class NegativeNumber(AlgorithmsErrors):
    """Ошибка: передано отрицательное число вместо неотрицательного"""

    def __init__(self) -> None:
        super().__init__("Число не должно быть отрицательным!")


class IncorrectTypePassed(AlgorithmsErrors):
    """Ошибка: аргумент имеет недопустимый тип"""

    def __init__(self, value: Any) -> None:
        super().__init__(
            f"Передано неверное значение {value} типа данных {type(value).__name__}"
        )


class QueueEmpty(AlgorithmsErrors):
    """Ошибка: попытка просмотреть или извлечь элемент пустой очереди"""

    def __init__(self) -> None:
        super().__init__("Пустая очередь!")
