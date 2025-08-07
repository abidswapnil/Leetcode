class Solution:
    def countSubmatrices(self, grid: List[List[int]], k: int) -> int:
      if grid[0][0] > k: return 0
      
      ans = 0
      
      for i in range(len(grid)):
        prefixSum = 0
        for j in range(len(grid[0])):
          
          prefixSum += grid[i][j]
          if i: grid[i][j] = prefixSum + grid[i-1][j]
          else: grid[i][j] = prefixSum
          
          if grid[i][j] <= k:
            ans += 1
      
      return ans