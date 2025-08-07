class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
      s, d = [], []
      res = None
      for p in paths:
        s.append(p[0])
        d.append(p[1])
        
      for dst in d:
        if dst not in s:
          res = dst
      
      return res