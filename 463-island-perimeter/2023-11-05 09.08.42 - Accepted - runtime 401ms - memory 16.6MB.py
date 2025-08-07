class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
      s, cols, pCols, prev = 0,[], [], None
      
      for i in range(len(grid)):
        for j in range(len(grid[0])):
          if grid[i][j]:
            s += 4
            if prev is not None and j - prev == 1:
              s -= 2
            if j in pCols:
              s -= 2
            cols.append(j)
            prev = j
            
        pCols, cols, prev = cols, [], None
      
      return s
