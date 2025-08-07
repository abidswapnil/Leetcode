class Solution:
  def projectionArea(self, grid):
    yz,xz, zeros = 0, 0, 0
    stack = []
    
    for g in grid:
      zeros +=g.count(0)
    
    for i in range(len(grid)):
      for j in range(len(grid)):
        stack.append(grid[j][i])
      yz +=max(stack)
      stack.clear()
      
    for a in range(len(grid)):
      xz += max(grid[a])
    
    xy = len(grid)**2 - zeros
    return xy + yz + xz
    
  
s = Solution()
print(s.projectionArea([[1,1,1],[1,0,1], [1,1,1]]))