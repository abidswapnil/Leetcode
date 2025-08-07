class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
      out = []
      res = [x for x in range(1, n+1)]
      lst = itertools.combinations(res, k)
      
      for l in lst:
        out.append(list(l))
      
      return out