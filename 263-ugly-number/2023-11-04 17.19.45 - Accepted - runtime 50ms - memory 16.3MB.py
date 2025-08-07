class Solution:
    def isUgly(self, n: int) -> bool:
      p = [2, 3, 5]
      
      if n == 1:
        return True
      if not n:
        return False  
      
      i, d = 0, None
      while i < len(p):
        if not n % p[i]:
          d = n // p[i]
          if d in p or d == 1:
            return True
          i = 0
          n = d
        else:   
          i += 1  
      return False