class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
      prev, curr = None, None

      while k > 0:
        for i in range(len(grid)):
          for j in range(len(grid[0])):
            curr = grid[i][j]
            if prev is not None:
              grid[i][j] = prev
            prev = curr
        k -= 1
        grid[0][0] = curr
        
      return grid