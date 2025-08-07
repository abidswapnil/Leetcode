class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
      vals = {i:chr(96+i) for i in range(1, 27)}
      scr, val, res = [], 1, ''
      
      while n > 0:
        while n and k/n <= 26:
          k -= val
          n -= 1
          while n and k/n > 26:
            val += 1
            k -= 1
          scr.append(val)
          
      if k: scr[-1] += k
      for s in scr: res += vals[s]
      
      return res