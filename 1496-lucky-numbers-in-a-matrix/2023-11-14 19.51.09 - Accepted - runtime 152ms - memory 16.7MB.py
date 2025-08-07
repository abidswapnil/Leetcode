class Solution:
    def luckyNumbers (self, matrix: List[List[int]]) -> List[int]:
      res = []
      
      mins = [min(ro) for ro in matrix]
      t = [list(x) for x in zip(*matrix)]
      
      for i in t:
        for j in mins:
          if max(i) == j:
            res.append(j)
      
      return res