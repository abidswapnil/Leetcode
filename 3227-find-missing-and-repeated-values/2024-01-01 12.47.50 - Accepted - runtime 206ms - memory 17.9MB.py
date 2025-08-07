class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
      s = sorted(x for y in grid for x in y)
      m = {i + 1: 0 for i in range(len(grid) ** 2)}
      res = []
      
      for n in s:
        m[n] += 1
        if m[n] > 1: res.append(n)
        
      return res+[x for x in m if not m[x]]