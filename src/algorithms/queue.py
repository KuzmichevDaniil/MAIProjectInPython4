from typing import Any

from .errors import QueueEmpty


class Queue:
    """Очередь (FIFO). Первым выходит тот элемент, который добавили раньше"""

    def __init__(self) -> None:
        """Создаёт пустую очередь"""
        self.values = []

    def add(self, item: Any) -> None:
        """Добавляем элемент в конец очереди"""
        self.values.append(item)

    def get(self) -> Any:
        """Удаляем и возвращаем первый элемент. Если очередь пуста, вызываем QueueEmpty"""
        if self.values:
            return self.values.pop(0)
        else:
            raise QueueEmpty

    def peek(self) -> Any:
        """Возвращаем первый элемент без удаления. Если очередь пуста, вызываем QueueEmpty"""
        if self.values:
            return self.values[0]
        else:
            raise QueueEmpty

    def __len__(self) -> int:
        """Возвращаем кол-во элементов в очереди"""
        return len(self.values)

    def __bool__(self) -> bool:
        """Возвращаем True, если в очереди есть элементы. False - если нет"""
        return bool(self.values)
