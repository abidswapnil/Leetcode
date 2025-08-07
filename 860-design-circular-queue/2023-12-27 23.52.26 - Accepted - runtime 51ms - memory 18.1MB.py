class MyCircularQueue:
  
  def __init__(self, k: int):
    self.q = []
    self.k = k
  
  def enQueue(self, value: int) -> bool:
    if len(self.q) < self.k:
      self.q.append(value)
      return True
    return False
  
  def deQueue(self) -> bool:
    if self.q:
      self.q.pop(0)
      return True
    return False   
  
  def Front(self) -> int:
    return self.q[0] if self.q else -1
  
  def Rear(self) -> int:
    return self.q[-1] if self.q else -1
  
  def isEmpty(self) -> bool:
    return len(self.q) == 0
  
  def isFull(self) -> bool:
    return len(self.q) == self.k