class Solution:
    def canMakeSquare(self, grid: List[List[str]]) -> bool:
      m, n = len(grid), len(grid[0])

      for i in range(m-1):
        for j in range(n-1):
          temp = grid[i][j:j+2]+grid[i+1][j:j+2]
          temp = sum(0 if x == 'B' else 1 for x in temp)
          if temp == 0 or temp == 1 or temp == 3 or temp == 4:
            return True

      return False  