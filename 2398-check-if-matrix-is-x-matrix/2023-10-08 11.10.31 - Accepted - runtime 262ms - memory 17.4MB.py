class Solution:
    def checkXMatrix(self, grid: List[List[int]]) -> bool:
      i,j = 0, 0
      l = len(grid)
      
      while i < len(grid):
        while j < len(grid):
          if (i==j or j == l-1-i) and grid[i][j]:
            grid[i][j] = 1
            
          j += 1
        i += 1
        j = 0
      
      s = sum(sum(x) for x in grid)
        
      return s == 2*l-1 if len(grid) % 2 else s == 2*l