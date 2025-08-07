class Solution:
    def digitCount(self, num: str) -> bool:
      map = {}
      for i in range(len(num)):
        map[i] = num.count(str(i))
        
      number = ''.join(str(x) for x in map.values())
      
      return num == number 