import random
from .sorts import quick
from .errors import IncorrectTypePassed, NegativeNumber

def valid_generator(size: int) -> None:
  if not isinstance(size, int) or isinstance(size, bool):
    raise IncorrectTypePassed(size)
  
  if size < 0:
    raise NegativeNumber


def generator_random(size: int, seed: int = 1) -> list[int]:
  
  valid_generator(size)
  
  random.seed(seed)
  return [random.randint(-100, 100) for _ in range(size)]


def generator_sort(size: int, seed: int = 1) -> list[int]:
  return quick(generator_random(size, seed))


def generator_reverse(size: int, seed: int = 1) -> list[int]:
  lst = generator_random(size, seed)
  return quick(lst)[::-1]


def generator_nearly_sort(size: int, seed: int = 1) -> list[int]:
  lst = quick(generator_random(size, seed))
  
  for i in range(0, len(lst) - 1, 3):
    lst[i], lst[i+1] = lst[i+1], lst[i]
    
  return lst


def generator_more_duplicate(size: int, seed: int = 1) -> list[int]:
  
  valid_generator(size)
  
  random.seed(seed)
  return [random.randint(-5, 5) for _ in range(size)]
