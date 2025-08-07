class Solution:
    def onesMinusZeros(self, grid: List[List[int]]) -> List[List[int]]:
      cols = [list(x) for x in zip(*grid)]
      
      res = [[0 for _ in range(len(grid[0]))] for _ in range(len(grid))]
      
      onesRow = [x.count(1) for x in grid]
      onesCol = [x.count(1) for x in cols]
      
      zeroRow = [x.count(0) for x in grid]
      zeroCol = [x.count(0) for x in cols]
      
      for i in range(len(grid)):
        for j in range(len(grid[0])):
          res[i][j] = onesRow[i]+onesCol[j] - zeroRow[i]-zeroCol[j]

      
      return res