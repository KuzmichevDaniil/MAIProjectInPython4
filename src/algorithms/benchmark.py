import csv
import time

from .errors import AlgorithmsErrors
from .generators import (
    generator_more_duplicate,
    generator_nearly_sort,
    generator_random,
    generator_reverse,
    generator_sort,
)
from .sorts import insertion, quick

COLUMNS = ["Algorithm", "Generator", "Size", "Repeats", "Average time (sec)"]


def measurement_result(sort_func, lst: list, exp: list) -> float:
    """Измеряем время одного запуска сортировки и проверяем результат"""

    start = time.perf_counter()
    res = sort_func(lst)
    end = time.perf_counter()

    diff = end - start

    if res != exp:
        raise AlgorithmsErrors("Неверный результат сортировки")

    return diff


def benchmark(sort_func, lst: list) -> float:
    """Возвращаем среднее время сортировки в секундах за 10 запусков"""

    exp = sorted(lst)
    count = 0.0

    for _ in range(10):
        count += measurement_result(sort_func, lst.copy(), exp)

    return count / 10


def benchmark_run() -> None:
    """Сравниваем две сортировки на пяти типах списков и сохраняем результаты в benchmark.csv"""

    res_benchmark = []

    algorithms = {
        "Insertion": insertion,
        "Quick": quick,
    }

    generators = {
        "Random": generator_random,
        "Sort": generator_sort,
        "Reverse": generator_reverse,
        "Nearly": generator_nearly_sort,
        "Duplicate": generator_more_duplicate,
    }

    for size in [100, 1000, 10000]:
        for generator_name, generator in generators.items():
            lst = generator(size)

            for algorithm_name, algorithm in algorithms.items():
                average_time = benchmark(algorithm, lst)
                res_benchmark.append(
                    (algorithm_name, generator_name, size, 10, average_time)
                )

    with open("benchmark.csv", "w", newline="", encoding="utf-8") as file:
        write_in_csv = csv.writer(file)
        write_in_csv.writerow(COLUMNS)
        write_in_csv.writerows(res_benchmark)
