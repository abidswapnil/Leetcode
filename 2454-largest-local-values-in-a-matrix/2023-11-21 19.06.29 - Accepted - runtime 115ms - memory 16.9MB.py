class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
      mat, col = [], []
      
      for i in range(len(grid) - 2):
        for j in range(len(grid[0]) - 2):
          mx = max(0, max(grid[i][j:j + 3] + grid[i + 1][j:j + 3] + grid[i + 2][j:j + 3]))
          col.append(mx)
        mat.append(col)
        col = []
      
      return mat