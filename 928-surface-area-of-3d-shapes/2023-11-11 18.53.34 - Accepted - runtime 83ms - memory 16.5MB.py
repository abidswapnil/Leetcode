class Solution:
    def surfaceArea(self, grid: List[List[int]]) -> int:
      A, s = 0, 0
      for i in range(len(grid)):
        for j in range(len(grid[0])):
          if grid[i][j] > 0:
            s += 1
            B = 5 * grid[i][j] - (grid[i][j] - 1)
            A += B
            if not i and not j:
              A = A
            elif i>0 and j>0:
              A -= 2*min(grid[i][j], grid[i][j-1]) + 2*min(grid[i-1][j], grid[i][j])
            elif not i and j > 0:
              A -= 2*min(grid[i][j], grid[i][j-1])
            else:
              A -= 2*min(grid[i][j], grid[i-1][j])
      return A + s