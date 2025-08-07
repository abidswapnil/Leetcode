class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
      teams = [0]*len(grid)
      
      for i in range(len(grid)):
        for j in range(len(grid[0])):
          if grid[i][j]:
            teams[i] += 1
      
      return teams.index(max(teams))