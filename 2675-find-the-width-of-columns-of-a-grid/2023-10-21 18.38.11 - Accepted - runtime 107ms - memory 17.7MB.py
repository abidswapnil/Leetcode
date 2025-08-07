class Solution:
    def findColumnWidth(self, grid: List[List[int]]) -> List[int]:
      res = [list(x) for x in zip(*grid)]
      
      for r in range(len(res)):
        for c in range(len(res[0])):
          res[r][c] = len(str(res[r][c]))
          
      return [max(x) for x in res]