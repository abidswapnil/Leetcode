class Solution:
    def countSubmatrices(self, grid: List[List[int]], k: int) -> int:
      if grid[0][0] > k: return 0
      
      ans = 0
      sumMap = {col:[] for col in range(len(grid[0]))}
      
      for i in range(len(grid)):
        prefixSum = 0
        for j in range(len(grid[0])):
          
          prefixSum += grid[i][j]
          if not sumMap[j]: sumMap[j] += [prefixSum]
          else: sumMap[j] += [sumMap[j][-1]+prefixSum]
          
          if sumMap[j][-1] <= k:
            ans += 1
      
      return ans