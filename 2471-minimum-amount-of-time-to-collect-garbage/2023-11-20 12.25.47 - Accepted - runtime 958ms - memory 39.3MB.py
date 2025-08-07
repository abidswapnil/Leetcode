class Solution:
    def garbageCollection(self, garbage: List[str], travel: List[int]) -> int:
      tot, g, prev = 0, ['G', 'P', 'M'], None
      
      for i in range(3):
        for j in range(len(garbage)):
          p = garbage[j].count(g[i])
          if p:
            tot += sum(travel[prev:j]) + p
            prev = j
        prev = None
      
      return tot