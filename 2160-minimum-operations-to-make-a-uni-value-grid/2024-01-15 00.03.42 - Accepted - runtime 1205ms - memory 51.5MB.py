class Solution:
    def minOperations(self, grid: List[List[int]], x: int) -> int:
      grid, res= sorted(y for x in grid for y in x), 0
      mid = len(grid)//2
      
      for i in range(len(grid)):
        if i < mid:
          res += (grid[mid]-grid[i])/x
        elif i > mid:
          res += (grid[i]-grid[mid])/x
        
        if res != int(res): return -1
      
      return int(res)