class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
      scr, val = [], 1
      
      while n > 0:
        while n and k/n <= 26:
          k -= val
          n -= 1
          while n and k/n > 26:
            val += 1
            k -= 1
          scr.append(chr(val+96))
          
      if k: scr[-1] = chr(ord(scr[-1])+k)
      return ''.join(scr)