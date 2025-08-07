class Solution:
    def maxIncreaseKeepingSkyline(self, grid: List[List[int]]) -> int:
      s, cols = 0, [list(x) for x in zip(*grid)]
      
      for i in range(len(grid)):
        for j in range(len(grid[0])):
          s += min(max(grid[i]), max(cols[j])) - grid[i][j]
          
      return s