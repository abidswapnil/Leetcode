class Solution:
    def checkXMatrix(self, grid: List[List[int]]) -> bool:
      i, l = 0, len(grid)
      
      while i < len(grid):
        if grid[i][i]: grid[i][i] = 1
        if grid[i][l-1-i]: grid[i][l-1-i] = 1
            
        i += 1
      
      s = sum(sum(x) for x in grid)
        
      return s == 2*l-1 if len(grid) % 2 else s == 2*l