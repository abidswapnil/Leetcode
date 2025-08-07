class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
      map = {i + 1: [] for i in range(n)}
      if not trust and n>1: return -1

      for t in trust: map[t[0]] += [t[1]]
      cand = None
      
      for m in map:
        if not len(map[m]): cand = m
        
      for m in map:
        if map[m] and cand not in map[m]: return -1
      return cand




        