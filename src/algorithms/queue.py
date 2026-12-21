from .errors import QueueEmpty

class Queue:
  def __init__(self):
    self.values = []
  
    
  def add(self, item):
    self.values.append(item)
    
  
  def get(self):
    if self.values:
      return self.values.pop(0)
    else:
      raise QueueEmpty
  
  
  def peek(self):
    if self.values:
      return self.values[0]
    else:
      raise QueueEmpty
  
    
  def __len__(self):
    return len(self.values)
  
  
  def __bool__(self):
    return bool(self.values)