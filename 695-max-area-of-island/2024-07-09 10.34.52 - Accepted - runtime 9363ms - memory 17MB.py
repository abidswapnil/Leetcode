class Solution:
  def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    def bfs(r, c, area):
      visited = {(r, c)}
      q = deque([(r,c)])
      while q:
        r, c = q.popleft()
        for i, j in [(r+1, c), (r, c+1), (r-1, c), (r, c-1)]:
          if 0 <= i < m and 0 <= j < n and grid[i][j] and (i, j) not in visited:
            area += 1
            q.append((i, j))
            visited.add((i, j))
      return area
    
    
    maxArea = 0
    for i in range(m):
      for j in range(n):
        if grid[i][j]:
          maxArea = max(maxArea, bfs(i, j, 1))
    
    return maxArea