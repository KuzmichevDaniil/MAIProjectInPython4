import time
import csv
import statistics

from .generators import (
  generator_sort,
  generator_reverse,
  generator_nearly_sort,
  generator_more_duplicate,
  generator_random
)

from .sorts import insertion, quick

CSV_COLUMNS = ["Algorithm", "Generator", "Size", "Repeats", "Average time (sec)"]

def benchmark(sort_func, lst: list) -> float:
  measurement_result = []
  
  for _ in range(10):
    res = lst.copy()
    
    start = time.perf_counter()
    sort_func(res)
    end = time.perf_counter()
    
    measurement_result.append(end - start)
    
  return statistics.mean(measurement_result)#вычисляет среднее арифметическое замеров


def benchmark_run() -> None:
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
    "Duplicate": generator_more_duplicate
  }
  
  for size in [100, 1000, 10000]:
    for generator_name, generator in generators.items():
      lst = generator(size)
      
      for algorithm_name, algorithm in algorithms.items():
        average_time = benchmark(algorithm, lst)
        res_benchmark.append({
          "Algorithm": algorithm_name,
          "Generator": generator_name,
          "Size": size,
          "Repeats": 10,
          "Average time (sec)": average_time,
        })
        
  with open("benchmark.csv", "w", newline="", encoding="utf-8") as file:
    write_dict = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
    write_dict.writeheader()
    write_dict.writerows(res_benchmark)