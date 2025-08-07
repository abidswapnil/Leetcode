class Solution:
    def minSteps(self, s: str, t: str) -> int:
      a = Counter(s)
      b = Counter(t)
      res = 0
      
      for k in b:
        if k in a:
          if b[k] > a[k]:
            res += b[k] - a[k]
        else:
          res += b[k]
      
      return res