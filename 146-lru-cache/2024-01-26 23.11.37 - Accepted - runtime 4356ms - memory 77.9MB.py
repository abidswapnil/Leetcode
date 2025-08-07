class LRUCache:

    def __init__(self, capacity: int):
      self.size = capacity
      self.cache = defaultdict()
      self.priorityQueue = []
   

    def get(self, key: int) -> int:
      if key in self.priorityQueue: 
        self.priorityQueue.remove(key)

      if key in self.cache:
        self.priorityQueue += [key]
        return self.cache[key]
      else: return -1
     

    def put(self, key: int, value: int) -> None:
      size = len(self.cache.keys())

      if key in self.priorityQueue: 
        self.priorityQueue.remove(key)
      self.priorityQueue += [key]

      if key in self.cache: 
        self.cache[key] = value
      elif size < self.size: 
        self.cache.setdefault(key, value)
          
      elif self.priorityQueue:
        if self.priorityQueue[0] in self.cache:
          self.cache.pop(self.priorityQueue.pop(0))
        self.cache.setdefault(key, value)

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)