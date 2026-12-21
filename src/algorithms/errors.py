class AlgorithmsErrors(Exception):
  pass


class NegativeNumber(AlgorithmsErrors):
  def __init__(self):
    super().__init__("Число не должно быть отрицательным!")
    

class IncorrectTypePassed(AlgorithmsErrors):
  def __init__(self, value):
    super().__init__(f"Передан неверный тип данных {value}")
    
class QueueEmpty(AlgorithmsErrors):
  def __init__(self):
    super().__init__("Пустая очередь!")