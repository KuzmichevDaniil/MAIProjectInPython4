from typing import Any

from .errors import QueueEmpty

class Queue:
  def __init__(self) -> None:
    self.values = []
  
    
  def add(self, item: Any) -> None:
    self.values.append(item)
    
  
  def get(self) -> Any:
    if self.values:
      return self.values.pop(0)
    else:
      raise QueueEmpty
  
  
  def peek(self) -> Any:
    if self.values:
      return self.values[0]
    else:
      raise QueueEmpty
  
    
  def __len__(self) -> int:
    return len(self.values)
  
  
  def __bool__(self) -> bool:
    return bool(self.values)