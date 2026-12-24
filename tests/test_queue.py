import pytest

from algorithms.errors import QueueEmpty
from algorithms.queue import Queue


def test_queue() -> None:
    """Проверяем основные операции очереди и соблюдение принципа FIFO"""

    queue = Queue()

    queue.add(24)
    queue.add(-5)
    queue.add(100)

    assert queue.peek() == 24
    assert len(queue) == 3
    assert queue.get() == 24
    assert len(queue) == 2
    assert queue
    assert queue.get() == -5
    assert queue.get() == 100
    assert len(queue) == 0
    assert not queue


def test_queue_empty() -> None:
    """Проверяем возникновение ошибки при обращении к пустой очереди"""

    queue = Queue()

    with pytest.raises(QueueEmpty):
        queue.get()

    with pytest.raises(QueueEmpty):
        queue.peek()
