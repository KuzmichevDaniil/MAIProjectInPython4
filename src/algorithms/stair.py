from .errors import IncorrectTypePassed, NegativeNumber

def stair_iter(n):
  if not isinstance(n, int) or isinstance(n, bool):
    raise IncorrectTypePassed
  if n < 0:
    raise NegativeNumber
  
  prev, curr = 1, 1
  for _ in range(2, n+1):
    prev, curr = curr, prev + curr
  
  return curr


def stair_recur(n):
  if not(isinstance(n, int)) or isinstance(n, float):
    raise IncorrectTypePassed
  if n < 0:
    raise NegativeNumber
  
  res = {0: 1, 1: 1}
  
  def cnt(key):
    if key not in res.keys():
      res[key] = stair_recur(n-1) + stair_recur(n-2)
      
    return res[key]
  
  return cnt(n)