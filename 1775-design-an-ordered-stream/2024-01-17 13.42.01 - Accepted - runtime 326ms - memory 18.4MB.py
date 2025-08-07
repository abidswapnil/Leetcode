class OrderedStream:

    def __init__(self, n: int):
      self.stream = {i+1: None for i in range(n)}
      self.tmp = []  

    def insert(self, idKey: int, value: str) -> List[str]:
      ans = []
      self.stream[idKey] = value
      
      for k in self.stream:
        if self.stream[k] and self.stream[k] not in self.tmp:
          ans.append(self.stream[k])
        elif not self.stream[k]:
          self.tmp += ans
          return ans

      self.tmp += ans  
      return ans  


# Your OrderedStream object will be instantiated and called as such:
# obj = OrderedStream(n)
# param_1 = obj.insert(idKey,value)